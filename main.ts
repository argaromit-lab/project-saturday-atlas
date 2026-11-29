import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const image = new URL("./entry.png", import.meta.url);
const bytes = readFileSync(image);
const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const maxBytes = 1_048_576;

function fail(message: string): never {
  console.error(`entry.png: ${message}`);
  process.exit(1);
}

if (bytes.length > maxBytes) fail(`exceeds the ${maxBytes}-byte image limit`);
if (bytes.length < 33 || !bytes.subarray(0, 8).equals(signature)) fail("is not a complete PNG");
if (bytes.readUInt32BE(16) !== 1024 || bytes.readUInt32BE(20) !== 1024) {
  fail("must be exactly 1024×1024 pixels");
}

const crcTable = new Uint32Array(256);
for (let n = 0; n < 256; n++) {
  let value = n;
  for (let bit = 0; bit < 8; bit++) value = (value & 1) ? (0xedb88320 ^ (value >>> 1)) : (value >>> 1);
  crcTable[n] = value >>> 0;
}

function crc32(start: number, end: number): number {
  let crc = 0xffffffff;
  for (let at = start; at < end; at++) crc = crcTable[(crc ^ bytes[at]) & 0xff] ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}

let offset = 8;
let sawHeader = false;
let sawImageData = false;
let sawEnd = false;
while (offset + 12 <= bytes.length) {
  const length = bytes.readUInt32BE(offset);
  const typeStart = offset + 4;
  const dataEnd = typeStart + 4 + length;
  const chunkEnd = dataEnd + 4;
  if (chunkEnd > bytes.length) fail("contains a truncated PNG chunk");
  const type = bytes.toString("ascii", typeStart, typeStart + 4);
  if (bytes.readUInt32BE(dataEnd) !== crc32(typeStart, dataEnd)) fail(`has a bad ${type} chunk checksum`);
  if (offset === 8 && type !== "IHDR") fail("does not begin with IHDR");
  if (type === "IHDR") {
    if (sawHeader || length !== 13) fail("has an invalid IHDR chunk");
    sawHeader = true;
  } else if (type === "IDAT") {
    if (!sawHeader || sawEnd) fail("has an out-of-order IDAT chunk");
    sawImageData = true;
  } else if (type === "IEND") {
    if (length !== 0 || !sawImageData || sawEnd) fail("has an invalid IEND chunk");
    sawEnd = true;
    if (chunkEnd !== bytes.length) fail("contains bytes after IEND");
  } else if (!/^(PLTE|tRNS)$/.test(type)) {
    fail(`contains an unsupported ${type} chunk`);
  }
  offset = chunkEnd;
}
if (offset !== bytes.length || !sawHeader || !sawImageData || !sawEnd) fail("is not a whole PNG");

const destination = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(destination, { recursive: true });
copyFileSync(image, join(destination, "entry.png"));
