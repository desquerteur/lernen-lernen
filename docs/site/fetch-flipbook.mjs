#!/usr/bin/env node
// Downloads the current page images of "Lernen lernen" for the 3D book before
// the site build, so the book on the site always matches the GitHub repository.
//
//   node scripts/content/fetch-flipbook.mjs   (part of `npm run content`)
//
// Source: the rolling release `flipbook-latest` of desquerteur/lernen-lernen,
// published by the book's sync job (tools/autosync.py there) on every commit
// to main. No token needed: the repo is public.
//
// Output:
//   public/books/lernen-lernen/<build>/   page images + manifest (build = book commit)
//   src/data/lernen-lernen-book.json      { base, manifest } for the page to import
//
// The <build> folder changes with every book commit, so the images can be served
// with immutable caching. A failed download fails the build on purpose: Netlify
// then keeps the previous deploy instead of publishing a page without the book.
// The tar.gz is unpacked here (no external tar: Windows and Linux behave alike).
import { mkdir, rm, writeFile } from 'node:fs/promises';
import { gunzipSync } from 'node:zlib';
import { dirname, join, normalize, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const RELEASE = 'https://github.com/desquerteur/lernen-lernen/releases/download/flipbook-latest/';
const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const booksDir = join(root, 'public', 'books', 'lernen-lernen');
const dataFile = join(root, 'src', 'data', 'lernen-lernen-book.json');

async function download(name) {
  const res = await fetch(RELEASE + name, {
    headers: { 'User-Agent': 'desquerteur-site' },
    signal: AbortSignal.timeout(180000),
  });
  if (!res.ok) throw new Error(`${res.status} ${res.statusText} for ${RELEASE + name}`);
  return Buffer.from(await res.arrayBuffer());
}

/** Unpacks a plain (ustar/pax) tar buffer into dir; regular files only. */
async function untar(buf, dir) {
  let pos = 0;
  let count = 0;
  const base = normalize(dir + sep);
  while (pos + 512 <= buf.length) {
    const header = buf.subarray(pos, pos + 512);
    if (header.every((b) => b === 0)) break; // end-of-archive blocks
    const name = header.toString('utf8', 0, 100).replace(/\0.*$/s, '');
    const prefix = header.toString('utf8', 345, 500).replace(/\0.*$/s, '');
    const size = parseInt(header.toString('utf8', 124, 136).replace(/\0.*$/s, '').trim() || '0', 8);
    const type = String.fromCharCode(header[156]);
    pos += 512;
    const full = (prefix ? prefix + '/' : '') + name;
    if (type === '0' || type === '\0') {
      const target = normalize(join(dir, full));
      if (!target.startsWith(base)) throw new Error(`refusing to write outside ${dir}: ${full}`);
      await mkdir(dirname(target), { recursive: true });
      await writeFile(target, buf.subarray(pos, pos + size));
      count++;
    } // directories are created on demand; pax headers and others are skipped
    pos += Math.ceil(size / 512) * 512;
  }
  return count;
}

const manifest = JSON.parse((await download('manifest.json')).toString('utf8'));
const build = String(manifest.build || 'dev').replace(/[^a-z0-9.-]/gi, '');
const target = join(booksDir, build);

const archive = await download('flipbook.tar.gz');
await rm(booksDir, { recursive: true, force: true });
await mkdir(target, { recursive: true });
const files = await untar(gunzipSync(archive), target);
if (files < manifest.pageCount) throw new Error(`archive had only ${files} files for ${manifest.pageCount} pages`);

await mkdir(dirname(dataFile), { recursive: true });
await writeFile(dataFile, JSON.stringify({ base: `/books/lernen-lernen/${build}/`, manifest }, null, 1) + '\n');
console.log(
  `flipbook: ${manifest.pageCount} pages, ${files} files, build ${build} (${manifest.builtAt}) -> public/books/lernen-lernen/${build}/`,
);
