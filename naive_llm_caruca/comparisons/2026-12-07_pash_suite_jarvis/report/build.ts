/**
 * ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
 * caruca-naive-llm build script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
 * Licensed under the PolyForm Noncommercial License 1.0.0
 * https://polyformproject.org/licenses/noncommercial/1.0.0
 * Noncommercial use only. Commercial use is prohibited.
 * ATTRIBUTION-NOTICE:END
 *
 * Builds report.pdf from report.html + report.css (task 025, the JARVIS report).
 * Run from the repo root:  npx tsx naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/report/build.ts
 *
 * report.html is written by make_report.py from numbers.json (make_figures.py), so every number in the text comes from
 * the records. This script injects the repo's brand fonts and colour tokens (scripts/md-to-pdf/tokens.ts), renders
 * Letter portrait with Chromium (puppeteer), and stamps the running head and foot with pdf-lib in Lexend Deca
 * (Chromium's own header templates fall back to Times; see DESIGN.md). A short report: no cross-reference passes.
 */
import fs from "fs";
import path from "path";
import { pathToFileURL } from "url";
import puppeteer from "puppeteer";
import { PDFDocument, rgb } from "pdf-lib";
import fontkit from "@pdf-lib/fontkit";
import { fontFaceCss, tokensCss, TOKENS } from "../../../../scripts/md-to-pdf/tokens";
import { LOGO_DATA_URI } from "../../../../scripts/md-to-pdf/assets/logo-base64";

const HERE = __dirname;
const FONTS = path.resolve(HERE, "../../../../scripts/md-to-pdf/fonts");
const PT = 72;
const MARGIN = { top: 0.95 * PT, bottom: 0.8 * PT, left: 0.8 * PT, right: 0.8 * PT };

function hex(h: string) {
  const n = parseInt(h.slice(1), 16);
  return rgb(((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255);
}

async function main() {
  const html = fs.readFileSync(path.join(HERE, "report.html"), "utf8");
  const css = fs.readFileSync(path.join(HERE, "report.css"), "utf8");
  const page = html.replace("</head>", `<style>${fontFaceCss()}${tokensCss()}</style>\n<style>${css}</style>\n<base href="${pathToFileURL(HERE + "/").href}">\n</head>`);
  const tmp = path.join(HERE, ".report.render.html");
  fs.writeFileSync(tmp, page);
  const title = (html.match(/<title>([^<]*)<\/title>/) ?? [, "Report"])[1]!.replace(/&#39;|&rsquo;/g, "'");
  const running = (html.match(/<meta name="running-title" content="([^"]*)"/) ?? [, title])[1]!;

  const browser = await puppeteer.launch({ headless: true, args: ["--no-sandbox", "--disable-setuid-sandbox"] });
  const p = await browser.newPage();
  await p.goto(pathToFileURL(tmp).href, { waitUntil: "networkidle0" });
  await p.emulateMediaType("print");
  const bytes = await p.pdf({
    format: "Letter", printBackground: true, displayHeaderFooter: false, tagged: true,
    margin: { top: `${MARGIN.top / PT}in`, bottom: `${MARGIN.bottom / PT}in`, left: `${MARGIN.left / PT}in`, right: `${MARGIN.right / PT}in` },
  });
  await browser.close();
  fs.unlinkSync(tmp);

  const doc = await PDFDocument.load(bytes);
  doc.registerFontkit(fontkit);
  doc.setTitle(title, { showInWindowTitleBar: true });
  doc.setAuthor("Tiran Dagan");
  const regular = await doc.embedFont(fs.readFileSync(path.join(FONTS, "LexendDeca-Regular.ttf")), { subset: false });
  const semibold = await doc.embedFont(fs.readFileSync(path.join(FONTS, "LexendDeca-SemiBold.ttf")), { subset: false });
  const logo = await doc.embedPng(Buffer.from(LOGO_DATA_URI.split(",")[1], "base64"));
  const ink = hex(TOKENS.color.ink), grey = hex(TOKENS.color.gray500), rule = hex(TOKENS.color.borderSubtle);
  const pages = doc.getPages(), total = pages.length, size = 7.6;
  pages.forEach((pg, i) => {
    const { width, height } = pg.getSize();
    const x0 = MARGIN.left, x1 = width - MARGIN.right;
    const footY = MARGIN.bottom - 24;
    pg.drawLine({ start: { x: x0, y: footY + 11 }, end: { x: x1, y: footY + 11 }, thickness: 0.5, color: rule });
    const pn = `${i + 1} of ${total}`;
    pg.drawText(pn, { x: x1 - regular.widthOfTextAtSize(pn, size), y: footY, size, font: regular, color: grey });
    let left = running;
    // pdf-lib spaces the fi/ff/fl ligatures wrongly: draw each such pair in two pieces
    let lx = x0;
    for (const seg of left.split(/(?<=f)(?=[fil])/)) {
      pg.drawText(seg, { x: lx, y: footY, size, font: regular, color: grey });
      lx += regular.widthOfTextAtSize(seg, size);
    }
    if (i > 0) {
      const headY = height - MARGIN.top + 24;
      const logoH = 11, logoW = (logo.width / logo.height) * logoH;
      pg.drawImage(logo, { x: x0, y: headY - 2, width: logoW, height: logoH });
      pg.drawText("Caruca v2", { x: x0 + logoW + 5, y: headY, size, font: semibold, color: ink });
      pg.drawLine({ start: { x: x0, y: headY - 7 }, end: { x: x1, y: headY - 7 }, thickness: 0.5, color: rule });
    }
  });
  const out = await doc.save();
  fs.writeFileSync(path.join(HERE, "report.pdf"), out);
  console.log(`wrote report.pdf: ${total} pages, ${(out.length / 1024).toFixed(0)} KB`);
}

main().catch((e) => { console.error(e); process.exit(1); });
