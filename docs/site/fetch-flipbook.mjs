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
import { mkdir, readFile, rm, writeFile } from 'node:fs/promises';
import { spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';

const RELEASE = 'https://github.com/desquerteur/lernen-lernen/releases/download/flipbook-latest/';
const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const booksDir = join(root, 'public', 'books', 'lernen-lernen');
const dataFile = join(root, 'src', 'data', 'lernen-lernen-book.json');

async function download(name, to) {
  const res = await fetch(RELEASE + name, {
    headers: { 'User-Agent': 'desquerteur-site' },
    signal: AbortSignal.timeout(120000),
  });
  if (!res.ok) throw new Error(`${res.status} ${res.statusText} for ${RELEASE + name}`);
  await writeFile(to, Buffer.from(await res.arrayBuffer()));
}

const tmp = join(tmpdir(), `flipbook-${process.pid}`);
await mkdir(tmp, { recursive: true });
await download('manifest.json', join(tmp, 'manifest.json'));
const manifest = JSON.parse(await readFile(join(tmp, 'manifest.json'), 'utf8'));
const build = String(manifest.build || 'dev').replace(/[^a-z0-9.-]/gi, '');
const target = join(booksDir, build);

await rm(booksDir, { recursive: true, force: true });
await mkdir(target, { recursive: true });
await download('flipbook.tar.gz', join(tmp, 'flipbook.tar.gz'));
const tar = spawnSync('tar', ['-xzf', join(tmp, 'flipbook.tar.gz'), '-C', target], { stdio: 'inherit' });
if (tar.status !== 0) throw new Error('tar failed to extract flipbook.tar.gz');
await rm(tmp, { recursive: true, force: true });

await writeFile(dataFile, JSON.stringify({ base: `/books/lernen-lernen/${build}/`, manifest }, null, 1) + '\n');
console.log(
  `flipbook: ${manifest.pageCount} pages, build ${build} (${manifest.builtAt}) -> public/books/lernen-lernen/${build}/`,
);
