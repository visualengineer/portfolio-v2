
import { cp, rm, readdir, readFile, writeFile } from 'node:fs/promises';
import { join, basename } from 'node:path';
import { execFileSync } from 'node:child_process';
import { transform } from 'esbuild';

// Create a fresh production folder
await rm('build', { recursive: true, force: true });

await cp('dist', 'build', {
  recursive: true,
filter: path => !['.DS_Store', 'play.js'].includes(basename(path))
});

// Compile and compress Sass
execFileSync('sass', [
  '--style=compressed',
  '--no-source-map',
  'scss:build/css'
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
