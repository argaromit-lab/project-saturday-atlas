/** Produce a deterministic, indexed PNG from the authored 2048px raster. */
import { createRequire } from 'node:module';
import { resolve } from 'node:path';
import { writeFile } from 'node:fs/promises';
const require = createRequire(import.meta.url);
let sharp;
try { sharp = require('sharp'); }
catch { sharp = require(resolve(process.env.APPDATA, 'npm', 'node_modules', 'sharp')); }

const [input, output, palette = '256'] = process.argv.slice(2);
if (!input || !output) throw new Error('Usage: node compress.mjs input-2048-or-1024.png output.png [colours]');
const colours = Number(palette);
if (![128, 192, 256].includes(colours)) throw new Error('Use a measured 128, 192 or 256 colour palette.');
const image = sharp(input, { limitInputPixels: 2048 * 2048 });
const metadata = await image.metadata();
if (![1024, 2048].includes(metadata.width) || metadata.height !== metadata.width) throw new Error('Expected a 2048 × 2048 master or 1024 × 1024 shared-render raster.');
// Keep an explicitly non-indexed reference for honest text-edge/PSNR checks.
const resized = await image.clone().removeAlpha().resize(1024, 1024, { kernel: sharp.kernel.lanczos3 }).png({ palette: false }).toBuffer();
// Match fast-render.mjs's resize stage before the final explicit quantization.
// Sharp 0.35 enables its palette encoder when that helper requests effort: 8.
const sharedResize = metadata.width === 2048
  ? await image.clone().resize(1024, 1024, { kernel: sharp.kernel.lanczos3 }).png({ compressionLevel: 9, effort: 8 }).toBuffer()
  : resized;
const encodedWithDensity = await sharp(sharedResize).png({
  palette: true, colours, quality: 100, dither: 0,
  effort: 10, compressionLevel: 9, adaptiveFiltering: true,
}).toBuffer();
// DPI is irrelevant for this fixed-pixel entry. Remove only Sharp's optional
// density chunk so the existing strict PNG entrypoint stays unchanged.
const chunks = [encodedWithDensity.subarray(0, 8)];
for (let offset = 8; offset < encodedWithDensity.length;) {
  const length = encodedWithDensity.readUInt32BE(offset);
  const end = offset + length + 12;
  if (end > encodedWithDensity.length) throw new Error('Truncated PNG encoder output.');
  if (encodedWithDensity.toString('ascii', offset + 4, offset + 8) !== 'pHYs') chunks.push(encodedWithDensity.subarray(offset, end));
  offset = end;
}
const encoded = Buffer.concat(chunks);
await writeFile(output, encoded);
await writeFile(output.replace(/\.png$/i, '.lossless.png'), resized);
const originalPixels = await sharp(resized).raw().toBuffer();
const indexedPixels = await sharp(encoded).removeAlpha().raw().toBuffer();
let squaredError = 0;
for (let i = 0; i < originalPixels.length; i++) squaredError += (originalPixels[i] - indexedPixels[i]) ** 2;
const meanSquaredError = squaredError / originalPixels.length;
const psnr = meanSquaredError === 0 ? 99 : 10 * Math.log10(255 ** 2 / meanSquaredError);
const measured = await sharp(encoded).metadata();
if (measured.width !== 1024 || measured.height !== 1024 || !measured.isPalette) throw new Error('Indexed PNG export failed.');
console.log(JSON.stringify({ bytes: encoded.length, width: measured.width, height: measured.height, palette: measured.isPalette, colours, kernel: 'lanczos3', psnr_db: Number(psnr.toFixed(3)), sharp: sharp.versions.sharp, vips: sharp.versions.vips }));
