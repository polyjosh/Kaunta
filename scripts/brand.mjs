// Puts the PolySales logo kit (polysales-logo-kit/, the Price Tag) into the app
// under the file names the app links to. The kit is the logo's source: its files
// were drawn by polysales-logo-kit/source/build.py (outlined, kerned Manrope).
// Run after the kit changes:  node scripts/brand.mjs
import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';

const KIT = 'polysales-logo-kit';
const files = {
  'public/favicon.svg': 'svg/icon/favicon.svg',
  'public/brand/app-icon-192.png': 'png/icon-192.png',
  'public/brand/app-icon-512.png': 'png/icon-512.png',
  'public/brand/app-icon-maskable-192.png': 'png/icon-maskable-192.png',
  'public/brand/app-icon-maskable-512.png': 'png/icon-maskable-512.png',
  'public/brand/apple-touch-icon-180.png': 'png/apple-touch-icon.png',
  'public/brand/og-dark-1200x630.png': 'png/og-dark-1200x630.png',
};
for (const kind of ['horizontal', 'stacked']) {
  for (const tag of ['', '-tagline']) {
    for (const scheme of ['light', 'dark']) {
      const name = `lockup-${kind}${tag}-${scheme}.svg`;
      files[`public/brand/${name}`] = `svg/lockup/${name}`;
    }
  }
}

for (const [to, from] of Object.entries(files)) {
  mkdirSync(dirname(to), { recursive: true });
  copyFileSync(`${KIT}/${from}`, to);
}
// favicon.ico from the kit's 16, 32 and 48 px PNGs, each drawn at its own size. (The
// kit's favicon.ico shrank the 48 px one, which left the 16 px image blurry.)
const sizes = [16, 32, 48].map((n) => [n, readFileSync(`${KIT}/png/favicon-${n}.png`)]);
const head = Buffer.alloc(6 + 16 * sizes.length);
head.writeUInt16LE(1, 2);
head.writeUInt16LE(sizes.length, 4);
let offset = head.length;
sizes.forEach(([n, png], i) => {
  const o = 6 + i * 16;
  head[o] = n;
  head[o + 1] = n;
  head.writeUInt16LE(1, o + 4); // colour planes
  head.writeUInt16LE(32, o + 6); // bits per pixel
  head.writeUInt32LE(png.length, o + 8);
  head.writeUInt32LE(offset, o + 12);
  offset += png.length;
});
writeFileSync('public/favicon.ico', Buffer.concat([head, ...sizes.map(([, png]) => png)]));

console.log(`${Object.keys(files).length + 1} logo files from ${KIT}/ (favicon.ico built from its PNGs)`);
