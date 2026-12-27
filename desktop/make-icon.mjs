// 把仓库里的 SVG 应用图标栅格化成 512×512 PNG，供 electron-builder 转 ICO
import { readFileSync, mkdirSync } from 'node:fs';
import sharp from 'sharp';

mkdirSync('build', { recursive: true });
const svg = readFileSync(new URL('../icons/app-icon.svg', import.meta.url));
await sharp(svg, { density: 384 }).resize(512, 512).png().toFile('build/icon.png');
console.log('icon ok: build/icon.png 512x512');
