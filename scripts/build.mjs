
import { cp, rm, readdir, readFile, writeFile } from 'node:fs/promises';
import { join, basename, relative } from 'node:path';
import { execFileSync } from 'node:child_process';
import { transform } from 'esbuild';

// Create a fresh production folder
await rm('build', { recursive: true, force: true });

const sandboxPaths = new Set([join('sandbox'), join('css', 'sandbox')]);
await cp('dist', 'build', {
  recursive: true,
  filter: path => !['.DS_Store', 'play.js'].includes(basename(path)) &&
  !sandboxPaths.has(relative('dist', path))
});

// Write the copyright year into the published HTML.
const copyrightYear = new Date().getUTCFullYear();
for (const file of await readdir('build', { recursive: true })) {
  if (!file.endsWith('.html')) continue;

  const path = join('build', file);
  const source = await readFile(path, 'utf8');
  const html = source.replace(/(<span data-copyright-year>)\d{4}(?=<\/span>)/g, (_, tag) => tag + copyrightYear);
  if (html !== source) await writeFile(path, html);
}

// Compile only top-level production entry points. Sass watches the sandbox locally.
const stylesheets = (await readdir('scss', { withFileTypes: true }))
.filter(file => file.isFile() && !file.name.startsWith('_') && file.name.endsWith('.scss'))
.map(file => `scss/${file.name}:build/css/${basename(file.name, '.scss')}.css`);
execFileSync('sass', [
  '--style=compressed',
  '--no-source-map',
  ...stylesheets
], {
  stdio: 'inherit'
});

// Minify CSS
for (const file of await readdir('build/css')) {
  if (!file.endsWith('.css')) continue;

  const path = join('build/css', file);
  const source = await readFile(path, 'utf8');
  const result = await transform(source, {
    loader: 'css',
    minify: true
  });

  await writeFile(path, result.code);
}

// Minify JavaScript
for (const file of await readdir('build/js')) {
  if (!file.endsWith('.js') || file.endsWith('.min.js')) continue;

  const path = join('build/js', file);
  const source = await readFile(path, 'utf8');
  const result = await transform(source, {
    loader: 'js',
    minify: true
  });

  await writeFile(path, result.code);

  if (['main.js', 'vue_referral.js'].includes(file)) {
    await writeFile(
      path.replace(/\.js$/, '.min.js'),
      result.code
    );
  }
}

console.log('Production build complete.');
