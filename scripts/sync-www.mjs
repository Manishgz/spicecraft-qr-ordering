import { cpSync, mkdirSync, rmSync } from 'node:fs';
import { join } from 'node:path';

const root = process.cwd();
const out = join(root, 'www');

rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });

for (const entry of ['index.html', 'manifest.json', 'sw.js', 'icons']) {
  cpSync(join(root, entry), join(out, entry), { recursive: true });
}

console.log('Synced web assets to www/');
