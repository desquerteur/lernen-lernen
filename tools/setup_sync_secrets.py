"""One-time setup for tools/autosync.py. Run with the secrets in the environment:

    GITHUB_TOKEN        token of the desquerteur account (contents + releases on lernen-lernen)
    NETLIFY_AUTH_TOKEN  Netlify personal access token (to create the build hooks)
    SITE_ID             Netlify site id (default: the desquerteur site)
    HOOKS               branches to build as name=branch pairs, comma-separated (default: main=main)

It creates the Netlify build hooks (or reuses the ones with the same title) and stores
the GitHub token and the hook ids in the Windows Credential Manager through Git
Credential Manager. Nothing secret is printed. Re-run it to rotate a token or to add
or move a hook; `HOOKS=preview=` (empty branch) removes that hook.
"""
import json
import os
import subprocess
import sys
import urllib.request

SITE = os.environ.get("SITE_ID", "6043dc76-3cac-4e89-a380-fc789a921d0c")
HOOKS = dict(h.split("=", 1) for h in os.environ.get("HOOKS", "main=main").split(",") if h)
ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}


def credential(action: str, host: str, username: str, password: str = "", path: str | None = None) -> None:
    q = f"protocol=https\nhost={host}\nusername={username}\n"
    if password:
        q += f"password={password}\n"
    if path:
        q += f"path={path}\n"
    subprocess.run(["git", "-c", "credential.useHttpPath=true", "credential", action], input=q + "\n",
                   text=True, check=True, env=ENV, capture_output=True)


def netlify(method: str, path: str, data: dict | None = None):
    req = urllib.request.Request("https://api.netlify.com/api/v1" + path, method=method,
                                 data=json.dumps(data).encode() if data else None,
                                 headers={"Authorization": f"Bearer {os.environ['NETLIFY_AUTH_TOKEN']}",
                                          "Content-Type": "application/json", "User-Agent": "lernen-lernen-setup"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
        return json.loads(body) if body else None


def main() -> int:
    gh = os.environ.get("GITHUB_TOKEN")
    if not gh:
        print("GITHUB_TOKEN missing")
        return 1
    credential("approve", "github.com", "desquerteur", gh)
    print("stored: GitHub token for desquerteur")
    if not os.environ.get("NETLIFY_AUTH_TOKEN"):
        print("NETLIFY_AUTH_TOKEN missing - hooks not set up")
        return 1
    existing = {h["title"]: h for h in netlify("GET", f"/sites/{SITE}/build_hooks")}
    for name, branch in HOOKS.items():
        title = f"lernen-lernen sync ({name})"
        hook = existing.get(title)
        if hook and (hook.get("branch") != branch or not branch):
            netlify("DELETE", f"/sites/{SITE}/build_hooks/{hook['id']}")
            hook = None
        if not branch:
            credential("reject", "api.netlify.com", "hook", path=f"build_hooks/{name}")
            print(f"removed: hook '{title}'")
            continue
        if not hook:
            hook = netlify("POST", f"/sites/{SITE}/build_hooks", {"title": title, "branch": branch})
        credential("approve", "api.netlify.com", "hook", hook["id"], f"build_hooks/{name}")
        print(f"stored: Netlify build hook '{title}' -> branch {branch}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
