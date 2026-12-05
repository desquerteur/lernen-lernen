"""Keep the website's 3D book in sync with this repository - without GitHub Actions.

Runs every few minutes from the Windows Task Scheduler on Noriel's PC (task
"LernenLernen-BookSync") inside a dedicated clone of this repo. Each run:

  1. git fetch; stop quietly if origin/main is what was published last.
  2. git merge --ff-only origin/main, then build the PDFs (build.py --strict)
     and render the page images (tools/render_flipbook.py).
  3. Publish to the rolling GitHub release `flipbook-latest`:
     flipbook.tar.gz, manifest.json, lernen-lernen.pdf, lernen-lernen-a4.pdf,
     sync.json - and move the tag to the built commit.
  4. POST every stored Netlify build hook, so the site rebuilds and its build
     downloads the new assets (see docs/site/fetch-flipbook.mjs).

Secrets come from the Windows Credential Manager through Git Credential Manager
(`git credential fill`), stored once by tools/setup_sync_secrets.py:
  github.com / desquerteur            -> GitHub token (contents + releases)
  api.netlify.com/build_hooks/<name>  -> Netlify build hook id (one per branch)

State and log: build/autosync/ in the clone. After 5 failed attempts on the same
commit the job stops retrying until a new commit arrives (or --force).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys
import tarfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE_DIR = ROOT / "build" / "autosync"
STATE = STATE_DIR / "state.json"
LOG = STATE_DIR / "autosync.log"
LOCK = STATE_DIR / "lock"
REPO = "desquerteur/lernen-lernen"
TAG = "flipbook-latest"
HOOK_NAMES = ("main", "preview")
MAX_FAILS = 5
PY = sys.executable
GIT_ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}


def log(msg: str) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    line = f"{dt.datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    print(line)
    if LOG.exists() and LOG.stat().st_size > 512_000:
        LOG.replace(LOG.with_suffix(".log.1"))
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def git(*args: str) -> str:
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, env=GIT_ENV)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout.strip()


def credential(host: str, username: str, path: str | None = None) -> str | None:
    """Password stored for this host/path in the Windows Credential Manager, or None."""
    q = f"protocol=https\nhost={host}\nusername={username}\n" + (f"path={path}\n" if path else "") + "\n"
    r = subprocess.run(["git", "-c", "credential.useHttpPath=true", "credential", "fill"], input=q,
                       capture_output=True, text=True, env=GIT_ENV)
    for line in r.stdout.splitlines():
        if line.startswith("password="):
            return line[len("password="):]
    return None


def load_state() -> dict:
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


def save_state(st: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=1), encoding="utf-8")


# ---------- GitHub ----------
def gh(token: str, method: str, url: str, data: bytes | None = None,
       ctype: str = "application/json") -> dict | list | None:
    if url.startswith("/"):
        url = "https://api.github.com" + url
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
        "User-Agent": "lernen-lernen-autosync", "Content-Type": ctype,
        "X-GitHub-Api-Version": "2022-11-28"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            body = r.read()
            return json.loads(body) if body else None
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise RuntimeError(f"GitHub {method} {url}: {e.code} {e.read()[:300]!r}") from None


def publish(token: str, sha: str, files: list[Path]) -> None:
    date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    body = (f"Automatisch gebaut aus Commit `{sha[:7]}` ({date}). Diese Ausgabe folgt dem Stand von `main` "
            f"und speist das 3D-Buch auf desquerteur.com. Die nummerierten Ausgaben stehen unter Releases.\n\n"
            f"- `lernen-lernen.pdf` - Leseausgabe 17 x 24 cm\n- `lernen-lernen-a4.pdf` - A4 zum Ausdrucken\n"
            f"- `flipbook.tar.gz` + `manifest.json` - Seitenbilder fuer die Website\n")
    rel = gh(token, "GET", f"/repos/{REPO}/releases/tags/{TAG}")
    if rel is None:
        rel = gh(token, "POST", f"/repos/{REPO}/releases", json.dumps({
            "tag_name": TAG, "target_commitish": sha, "name": "Lernen lernen - aktueller Stand",
            "body": body, "prerelease": True, "make_latest": "false"}).encode())
    else:
        # Move the tag to the built commit, then refresh the text.
        moved = gh(token, "PATCH", f"/repos/{REPO}/git/refs/tags/{TAG}",
                   json.dumps({"sha": sha, "force": True}).encode())
        if moved is None:
            gh(token, "POST", f"/repos/{REPO}/git/refs", json.dumps({"ref": f"refs/tags/{TAG}", "sha": sha}).encode())
        gh(token, "PATCH", f"/repos/{REPO}/releases/{rel['id']}",
           json.dumps({"body": body, "prerelease": True}).encode())
    existing = {a["name"]: a["id"] for a in (rel.get("assets") or [])}
    upload = rel["upload_url"].split("{")[0]
    types = {".pdf": "application/pdf", ".json": "application/json", ".gz": "application/gzip"}
    for f in files:
        if f.name in existing:
            gh(token, "DELETE", f"/repos/{REPO}/releases/assets/{existing[f.name]}")
        gh(token, "POST", f"{upload}?name={urllib.parse.quote(f.name)}", f.read_bytes(),
           types.get(f.suffix, "application/octet-stream"))
        log(f"  uploaded {f.name} ({f.stat().st_size // 1024} KB)")


def trigger_hooks() -> list[str]:
    fired = []
    for name in HOOK_NAMES:
        hook_id = credential("api.netlify.com", "hook", f"build_hooks/{name}")
        if not hook_id:
            continue
        req = urllib.request.Request(
            f"https://api.netlify.com/build_hooks/{hook_id}?trigger_title=lernen-lernen+sync",
            data=b"", method="POST", headers={"User-Agent": "lernen-lernen-autosync"})
        try:
            with urllib.request.urlopen(req, timeout=30):
                fired.append(name)
        except urllib.error.HTTPError as e:
            log(f"  hook {name}: HTTP {e.code} (deleted on Netlify? run setup_sync_secrets.py again)")
    return fired


# ---------- main ----------
def sync(st: dict, sha: str) -> None:
    git("merge", "--ff-only", sha)
    log(f"building {sha[:7]}")
    subprocess.run([PY, "-I", str(ROOT / "build.py"), "--strict", "--pdf-only"], cwd=ROOT, check=True)
    subprocess.run([PY, "-I", str(ROOT / "tools" / "render_flipbook.py"),
                    "--pdf", str(ROOT / "build" / "lernen-lernen.pdf"),
                    "--out", str(ROOT / "build" / "flipbook"), "--build-id", sha[:7]], cwd=ROOT, check=True)
    out = ROOT / "build"
    tgz = out / "flipbook.tar.gz"
    with tarfile.open(tgz, "w:gz", compresslevel=6) as tar:
        tar.add(out / "flipbook", arcname=".")
    sync_json = out / "sync.json"
    sync_json.write_text(json.dumps({"commit": sha, "build": sha[:7],
                                     "builtAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}),
                         encoding="utf-8")
    token = credential("github.com", "desquerteur")
    if not token:
        raise RuntimeError("no GitHub token in the Credential Manager - run tools/setup_sync_secrets.py")
    publish(token, sha, [tgz, out / "flipbook" / "manifest.json", out / "lernen-lernen.pdf",
                         out / "lernen-lernen-a4.pdf", sync_json])
    fired = trigger_hooks()
    log(f"published {sha[:7]} to release {TAG}; Netlify hooks fired: {', '.join(fired) or 'none'}")
    st.update({"last_sha": sha, "ok": True, "fails": 0, "error": None,
               "published_at": dt.datetime.now().isoformat(timespec="seconds")})


def pid_alive(pid: str) -> bool:
    """True if a process with this id exists (Windows: tasklist)."""
    if not pid.isdigit():
        return False
    r = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True)
    return pid in r.stdout


def main() -> int:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    if LOCK.exists() and (dt.datetime.now().timestamp() - LOCK.stat().st_mtime) < 3600 and pid_alive(LOCK.read_text().strip()):
        return 0  # another run is still going
    # A lock whose process is gone (killed run, 2026-12-05) must not block the next hour.
    LOCK.write_text(str(os.getpid()))
    st = load_state()
    force = "--force" in sys.argv
    try:
        git("fetch", "--quiet", "origin", "main")
        sha = git("rev-parse", "origin/main")
        same = st.get("last_sha") == sha
        if same and not force and (st.get("ok") or st.get("fails", 0) >= MAX_FAILS):
            return 0
        try:
            sync(st, sha)
            return 0
        except Exception as e:  # noqa: BLE001 - the scheduler has no eyes, so log everything
            fails = st.get("fails", 0) + 1 if same else 1
            st.update({"last_sha": sha, "ok": False, "fails": fails, "error": str(e)[:500]})
            log(f"FAILED ({fails}/{MAX_FAILS}) on {sha[:7]}: {e}")
            if fails >= MAX_FAILS:
                log("giving up on this commit until main changes")
            return 1
    finally:
        save_state(st)
        LOCK.unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
