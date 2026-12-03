// SPDX-FileCopyrightText: 2026 Steve Prud'Homme
// SPDX-License-Identifier: GPL-3.0-or-later
// Optional documentation asset builder. Runtime application code does not use Node.js.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const sharp = require('sharp');
const root = path.resolve(__dirname, '..');
const output = path.join(root, 'docs', 'latex', 'assets');
const hash = data => crypto.createHash('sha256').update(data).digest('hex');
function safePath(file) {
  let current = file;
  while (current.startsWith(root)) {
    if (fs.existsSync(current)) {
      const stats = fs.lstatSync(current);
      if (stats.isSymbolicLink() || (stats.isFile() && stats.nlink > 1)) {
        throw new Error('Linked documentation asset refused: ' + current);
      }
    }
    if (current === root) break;
    current = path.dirname(current);
  }
}
(async () => {
  safePath(output);
  fs.mkdirSync(output, {recursive: true});
  const records = [];
  for (const name of fs.readdirSync(path.join(root, 'docs', 'images')).filter(n => n.endsWith('.svg')).sort()) {
    const source = path.join(root, 'docs', 'images', name);
    const target = path.join(output, name.replace(/\.svg$/, '.png'));
    safePath(source); safePath(target);
    const data = fs.readFileSync(source);
    // Explicit font fallback avoids platform-dependent generic font selection.
    const rendered = data.toString('utf8').replaceAll('font-family="sans-serif"',
      'font-family="Segoe UI, Arial, sans-serif"');
    const png = await sharp(Buffer.from(rendered), {density: 220}).resize({width: 2200}).png().toBuffer();
    fs.writeFileSync(target, png);
    records.push({source: 'docs/images/' + name, source_sha256: hash(data),
      output: 'docs/latex/assets/' + path.basename(target), output_sha256: hash(png)});
  }
  const inventory = path.join(output, 'sources.json'); safePath(inventory);
  fs.writeFileSync(inventory, JSON.stringify({schema_version: 1, renderer: 'sharp',
    renderer_version: sharp.versions.sharp, width: 2200, density: 220, images: records}, null, 2) + '\n');
  process.stdout.write('Manual images: ' + records.length + '\n');
})().catch(error => { process.stderr.write(String(error) + '\n'); process.exit(1); });
