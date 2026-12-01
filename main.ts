// Entry for Cutest Cat Picture Showdown: validate entry.png (PNG signature, <=1 MiB, <=1024x1024) and copy it to the output dir.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const data = readFileSync(src);

const MAX_BYTES = 1024 * 1024;
if (data.length > MAX_BYTES) {
  console.error(`entry.png too large: ${data.length} bytes > ${MAX_BYTES}`);
  process.exit(1);
}

const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < sig.length; i++) {
  if (data[i] !== sig[i]) {
    console.error("entry.png is not a PNG (bad signature)");
    process.exit(1);
  }
}

// IHDR width/height are big-endian uint32 at offsets 16 and 20.
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > 1024 || height > 1024 || width === 0 || height === 0) {
  console.error(`entry.png dimensions out of range: ${width}x${height}`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), data);
console.log(`entry.png OK: ${width}x${height}, ${data.length} bytes -> ${join(outDir, "entry.png")}`);
