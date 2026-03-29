const fs = require('fs');
const path = require('path');

const BASE = path.join(__dirname, '..');

function extractImages(mdFile, outDir, prefix) {
  console.log(`Extracting from ${mdFile}...`);
  const content = fs.readFileSync(mdFile, 'utf8');

  // Match: [imageN]: <data:image/png;base64,...> or [imageN]: data:image/png;base64,...
  const regex = /\[image(\d+)\]:\s*<?data:image\/(png|jpeg|jpg|webp);base64,([A-Za-z0-9+/=\r\n]+)>?/g;

  let match;
  let count = 0;

  while ((match = regex.exec(content)) !== null) {
    const idx = match[1];
    const ext = match[2] === 'jpeg' ? 'jpg' : match[2];
    const b64 = match[3].replace(/[\r\n]/g, '');
    const outPath = path.join(outDir, `${prefix}-${idx}.${ext}`);
    const buf = Buffer.from(b64, 'base64');
    fs.writeFileSync(outPath, buf);
    count++;
    if (count % 5 === 0) process.stdout.write(`  ${count} images extracted...\r`);
  }

  console.log(`  Done: ${count} images saved to ${outDir}`);
  return count;
}

const modelsOut = path.join(__dirname, 'images', 'models');
const flatlayOut = path.join(__dirname, 'images', 'flatlay');

fs.mkdirSync(modelsOut, { recursive: true });
fs.mkdirSync(flatlayOut, { recursive: true });

extractImages(path.join(BASE, 'modelimages.md'), modelsOut, 'model');
extractImages(path.join(BASE, '1of1 flat lays.md'), flatlayOut, 'flat');

console.log('\nAll done. Check website/images/models/ and website/images/flatlay/');
