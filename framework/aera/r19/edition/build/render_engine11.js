"use strict";

const fs = require("fs");
const path = require("path");
const { pathToFileURL } = require("url");
const katex = require(path.join(__dirname, "assets/katex/dist/katex.js"));

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderMath(source, displayMode, metrics, context) {
  // r02: supply font metrics for the unchanged native U+1F300 glyph inside its box.
  source = source.replaceAll("\\boxed{🌀}", "\\boxed{\\rule[-0.25em]{0pt}{1.3em}\\text{🌀}}");
  // KaTeX's text-mode middle-dot alias is absent; preserve the exact Unicode glyph.
  source = source.replace(/\\texttt\{([^{}]*)\}/g,(_,s)=>`\\texttt{${s.replaceAll('·','\\char"00B7 ')}}`);
  const overridePath = path.join(__dirname, "layout_overrides.json");
  if (displayMode && fs.existsSync(overridePath)) {
    const overrides = JSON.parse(fs.readFileSync(overridePath, "utf8"));
    const override = overrides.find(x => x.original.trim() === source.trim());
    if (override) source = override.replacement;
  }
  source = source.replaceAll("\\begin{psmallmatrix}", "\\left(\\begin{smallmatrix}").replaceAll("\\end{psmallmatrix}", "\\end{smallmatrix}\\right)");
  source = source.replace(/\\(?:begin|end)\{equation\*?\}/g, "")
    .replace(/\\label\{[^}]*\}/g, "").replace(/\\(?:notag|nonumber)\b/g, "")
    .replace(/\\(begin|end)\{align\*?\}/g,"\\$1{aligned}")
    .replace(/\\(begin|end)\{gather\*?\}/g,"\\$1{gathered}")
    .replace(/\\(begin|end)\{multline\*?\}/g,"\\$1{gathered}");
  try {
    const label = displayMode ? source.match(/\\tag\*?\{([^}]+)\}/)?.[1] : null;
    if (label) source = source.replace(/\\tag\*?\{[^}]+\}/g, "");
    const prosePanel=displayMode ? source.trim().match(/^(?:\\boxed\{)?\\(text|textbf)\{([^{}\\]+)\}\}?\s*[.,]?$/) : null;
    if(prosePanel) {
      metrics.displayEquations += 1;
      return `<div class="mathematical-prose${prosePanel[1]==='textbf'?' bold':''}">${escapeHtml(prosePanel[2])}</div>`+(label?`<span class="equation-number">(${escapeHtml(label)})</span>`:'');
    }
    const rendered = katex.renderToString(source, {
      displayMode,
      macros: {"\\mbox": "\\text{#1}", "\\centernot": "\\not", "\\cdotp":"\\cdot", "\\R":"\\mathbb{R}", "\\C":"\\mathbb{C}", "\\N":"\\mathbb{N}", "\\Z":"\\mathbb{Z}", "\\Q":"\\mathbb{Q}", "\\ket":"\\lvert #1\\rangle", "\\bra":"\\langle #1\\rvert", "\\braket":"\\langle #1\\rangle", "\\Tr":"\\operatorname{Tr}", "\\rank":"\\operatorname{rank}", "\\diag":"\\operatorname{diag}", "\\id":"\\operatorname{id}"},
      throwOnError: true,
      strict: false,
      output: "html",
      trust: false,
    });
    if (displayMode) metrics.displayEquations += 1;
    else metrics.inlineEquations += 1;
    return rendered + (label ? `<span class="equation-number">(${escapeHtml(label)})</span>` : "");
  } catch (error) {
    throw new Error(`KaTeX render failure in ${context}: ${error.message}\nSOURCE:\n${source}`);
  }
}

function inlineMarkup(text, metrics, context) {
  const pattern = /(`[^`]*`|(?<!\\)\$(?!\$)[^$\n]+(?<!\\)\$|\\\([\s\S]*?\\\)|\*\*[^*]+\*\*|\*[^*]+\*)/g;
  let cursor = 0;
  let output = "";
  for (const match of text.matchAll(pattern)) {
    output += escapeHtml(text.slice(cursor, match.index));
    const token = match[0];
    if (token.startsWith("`")) {
      output += `<code>${escapeHtml(token.slice(1, -1))}</code>`;
    } else if (token.startsWith("\\(")) {
      output += renderMath(token.slice(2, -2), false, metrics, context);
    } else if (token.startsWith("$")) {
      output += renderMath(token.slice(1, -1), false, metrics, context);
    } else if (token.startsWith("**")) {
      output += `<strong>${escapeHtml(token.slice(2, -2))}</strong>`;
    } else {
      output += `<em>${escapeHtml(token.slice(1, -1))}</em>`;
    }
    cursor = match.index + token.length;
  }
  output += escapeHtml(text.slice(cursor));
  return output;
}

function splitTableRow(line) {
  const marker = "__TOME_ESCAPED_PIPE__";
  return line.trim().replace(/^\|/, "").replace(/\|$/, "")
    .replace(/\\\|/g, marker)
    .split("|")
    .map((cell) => cell.trim().replaceAll(marker, "|"));
}

function isTableDelimiter(line) {
  return splitTableRow(line).every((cell) => /^:?-+:?$/.test(cell.replace(/\s/g, "")));
}

function looksLikeStandaloneMath(line) {
  const value = line.trim();
  if (!value || value.startsWith("#") || value.startsWith("|") || value.startsWith("- ")) return false;
  if (value.includes("\\(") || value.includes("\\)")) return false;
  if (/\\tag\{[^}]+\}/.test(value)) return true;
  if (!/(?:=|\\to\b|\\rightarrow\b|\\longrightarrow\b|\\mapsto\b|\\equiv\b)/.test(value)) return false;
  const proseProbe = value.replace(/\\[A-Za-z]+/g, " ").replace(/[{}_^=+\-*/(),.;:0-9]/g, " ");
  const proseWords = proseProbe.match(/[A-Za-z]{2,}/g) || [];
  return proseWords.length <= 2;
}

function markdownToHtml(markdown, chapter, metrics) {
  const lines = markdown.replace(/\r\n/g, "\n").split("\n");
  const html = [];
  let index = 0;
  const context = `${chapter.id} (${chapter.path})`;

  function isBoundary(line) {
    const trimmed = line.trim();
    return !trimmed || line.startsWith("#") || line.startsWith("|") || line.startsWith("- ") ||
      /^\d+\.\s/.test(line) || line.startsWith("```") || trimmed === "\\[" ||
      trimmed === "$$" || trimmed === "---" || /^>\s?/.test(line) ||
      /^!\[[^\]]*\]\([^)]+\)$/.test(trimmed) || looksLikeStandaloneMath(line);
  }

  while (index < lines.length) {
    const line = lines[index];
    const trimmed = line.trim();
    if (!trimmed || /^<!--.*-->$/.test(trimmed)) {
      index += 1;
      continue;
    }
    if (trimmed === "\\[" || trimmed === "$$") {
      const closing = trimmed === "\\[" ? "\\]" : "$$";
      const equationLines = [];
      index += 1;
      while (index < lines.length && lines[index].trim() !== closing) {
        equationLines.push(lines[index]);
        index += 1;
      }
      if (index >= lines.length) throw new Error(`unclosed display equation in ${context}`);
      const source = equationLines.join("\n").trim();
      html.push(`<div class="display-math">${renderMath(source, true, metrics, context)}</div>`);
      index += 1;
      continue;
    }
    if (line.startsWith("```")) {
      const codeLines = [];
      const language = line.slice(3).trim();
      index += 1;
      while (index < lines.length && !lines[index].startsWith("```")) {
        codeLines.push(lines[index]);
        index += 1;
      }
      if (index >= lines.length) throw new Error(`unclosed code fence in ${context}`);
      metrics.codeBlocks += 1;
      html.push(`<pre data-language="${escapeHtml(language)}"><code>${escapeHtml(codeLines.join("\n"))}</code></pre>`);
      index += 1;
      continue;
    }
    if (line.startsWith("### ")) {
      metrics.headings += 1;
      html.push(`<h3>${inlineMarkup(line.slice(4).trim(), metrics, context)}</h3>`);
      index += 1;
      continue;
    }
    if (line.startsWith("## ")) {
      metrics.headings += 1;
      html.push(`<h2>${inlineMarkup(line.slice(3).trim(), metrics, context)}</h2>`);
      index += 1;
      continue;
    }
    if (line.startsWith("# ")) {
      metrics.headings += 1;
      html.push(`<h1 class="volume-heading">${inlineMarkup(line.slice(2).trim(), metrics, context)}</h1>`);
      index += 1;
      continue;
    }
    if (line.startsWith("|")) {
      const tableLines = [];
      while (index < lines.length && lines[index].startsWith("|")) {
        tableLines.push(lines[index]);
        index += 1;
      }
      const rows = tableLines.filter((item) => !isTableDelimiter(item)).map(splitTableRow);
      if (rows.length) {
        metrics.tables += 1;
        metrics.tableRows += Math.max(0, rows.length - 1);
        html.push("<table><thead><tr>" + rows[0].map((cell) => `<th>${inlineMarkup(cell, metrics, context)}</th>`).join("") + "</tr></thead><tbody>");
        for (const row of rows.slice(1)) {
          html.push("<tr>" + row.map((cell) => `<td>${inlineMarkup(cell, metrics, context)}</td>`).join("") + "</tr>");
        }
        html.push("</tbody></table>");
      }
      continue;
    }
    if (line.startsWith("- ")) {
      html.push("<ul>");
      while (index < lines.length && lines[index].startsWith("- ")) {
        metrics.listItems += 1;
        html.push(`<li>${inlineMarkup(lines[index].slice(2), metrics, context)}</li>`);
        index += 1;
      }
      html.push("</ul>");
      continue;
    }
    if (/^\d+\.\s/.test(line)) {
      html.push("<ol>");
      while (index < lines.length && /^\d+\.\s/.test(lines[index])) {
        metrics.listItems += 1;
        html.push(`<li>${inlineMarkup(lines[index].replace(/^\d+\.\s+/, ""), metrics, context)}</li>`);
        index += 1;
      }
      html.push("</ol>");
      continue;
    }
    if (/^>\s?/.test(line)) {
      const quote = [];
      while (index < lines.length && /^>\s?/.test(lines[index])) {
        quote.push(lines[index].replace(/^>\s?/, ""));
        index += 1;
      }
      metrics.blockQuotes += 1;
      html.push(`<blockquote>${inlineMarkup(quote.join(" "), metrics, context)}</blockquote>`);
      continue;
    }
    const image = trimmed.match(/^!\[([^\]]*)\]\(([^)]+)\)$/);
    if (image) {
      const imagePath = path.resolve(path.dirname(chapter.path), image[2]);
      metrics.figures += 1;
      html.push(`<figure><img src="${pathToFileURL(imagePath).href}" alt="${escapeHtml(image[1])}"><figcaption>${escapeHtml(image[1])}</figcaption></figure>`);
      index += 1;
      continue;
    }
    if (trimmed === "---") {
      html.push("<hr>");
      index += 1;
      continue;
    }
    if (looksLikeStandaloneMath(line)) {
      html.push(`<div class="display-math standalone">${renderMath(trimmed, true, metrics, context)}</div>`);
      index += 1;
      continue;
    }

    const paragraphLines = [trimmed];
    index += 1;
    while (index < lines.length && !isBoundary(lines[index])) {
      paragraphLines.push(lines[index].trim());
      index += 1;
    }
    metrics.paragraphs += 1;
    html.push(`<p>${inlineMarkup(paragraphLines.join(" "), metrics, context)}</p>`);
  }
  return html.join("\n");
}

function publicationHtml(config, chapterHtml) {
  const katexCss = pathToFileURL(path.join(__dirname, "assets/katex/dist/katex.min.css")).href;
  const chapters = config.chapters.map((chapter, i) =>
    `<section class="chapter${i === 0 ? " first-chapter" : ""}" data-chapter-id="${escapeHtml(chapter.id)}">${chapterHtml[i]}</section>`
  ).join("\n");
  return `<!doctype html>
<html><head><meta charset="utf-8"><title>${escapeHtml(config.title)}</title>
<link rel="stylesheet" href="${katexCss}">
<style>
  @page { size: Letter; margin: 0.72in 0.68in 0.72in 0.68in; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; color: #17242b; font-family: Arial, Helvetica, sans-serif; font-size: 9.15pt; line-height: 1.43; }
  body { background: white; }
  /* The single approved title/Foreword/Abstract and master contents are
     assembled once. No browser unit adds its own title or contents. */
  .chapter { break-before: page; }
  .chapter.first-chapter { break-before: auto; }
  .volume-heading, .chapter h1 { color: #16566f; font-size: 17pt; line-height: 1.25; margin: 0 0 13pt; break-after:avoid; }
  h2 { color: #16566f; font-size: 12pt; line-height: 1.25; margin: 10pt 0 7pt; break-after: avoid; }
  h3 { color: #2d6e79; font-size: 10.5pt; line-height: 1.25; margin: 9pt 0 4pt; break-after: avoid; }
  h4 {color:#2d6e79;font-size:9.5pt;line-height:1.3;margin:8pt 0 4pt;break-after:avoid;}
  p { margin: 0 0 6.5pt; text-align: justify; orphans: 3; widows: 3; }
  code { font-family: Consolas, "Courier New", monospace; font-size: .88em; background: #f3f6f7; padding: 0 .12em; border-radius: 2px; }
  pre { white-space: pre-wrap; overflow-wrap:anywhere; border: .5pt solid #bbcdd3; background: #f5f7f8; padding: 7pt; break-inside: auto; }
  ul, ol { margin: 3pt 0 7pt 17pt; padding: 0; }
  li { margin: 0 0 2.5pt; }
  blockquote { border-left: 2pt solid #85aeba; margin: 5pt 0 8pt 8pt; padding: 2pt 0 2pt 9pt; color: #3f5661; }
  .notation-key { border-left: 1.2pt solid #50838b; color:#1c3942; background:#eff6f6;
    font: 10pt/1.43 Arial, Helvetica, sans-serif; position:relative; text-align:left;
    padding:5pt 8pt 5pt 9pt; margin:6pt 0 7pt; break-inside:avoid; break-after:avoid;
    orphans:3; widows:3; page-break-after:avoid; page-break-inside:avoid; }
  .notation-key strong { color:#16566f; }
  .notation-key .katex { font-size:1.05em; }
  a.measure {text-decoration:none; color:inherit; }
  .display-math > a.measure, .atlas-figure > a.measure {display:block;}
  .notation-key > a.measure.key {display:block; position:absolute; inset:0; }
  .display-math { margin: 7pt auto 8pt; padding: 6pt 8pt; border: .5pt solid #a9c4cc; background: #f2f7f8; text-align: center; overflow: hidden; break-inside: avoid; }
  .display-math .katex-display { margin: 0; }
  .display-math .katex { font-size: 1em; }
  .equation-number {display:block;text-align:right;font-size:8pt;line-height:1.1;color:#476578;margin-top:3pt;}
  .mathematical-prose {text-align:center;font-size:9.15pt;line-height:1.4;white-space:normal;}
  .mathematical-prose.bold {font-weight:700;}
  .display-math p {text-align:center;}
  .katex-display {white-space:normal;}
  .katex { white-space: normal; }
  table { width: 100%; border-collapse: collapse; margin: 6pt 0 9pt; font-size: 6.05pt; line-height: 1.23; }
  thead { display: table-header-group; }
  tr { break-inside: avoid; }
  th { color: #12334a; background: #ddebF0; font-weight: 700; }
  th, td { border: .3pt solid #b5c8cf; padding: 2.1pt; text-align: left; vertical-align: top; overflow-wrap: anywhere; }
  figure { margin: 8pt auto; text-align: center; break-inside: avoid; }
  figure img { max-width: 100%; max-height: 7in; }
  figcaption { color: #526b76; font-size: 8pt; margin-top: 3pt; }
  .atlas-figure { width:100%; margin:9pt auto 10pt; padding:0; break-before:auto; break-after:auto; break-inside:avoid; }
  .atlas-figure img { display:block; height:auto; max-height:none; margin:0 auto; }
  .atlas-figure figcaption { text-align:justify; font-size:8.1pt; line-height:1.32; color:#304b58; margin-top:5pt; }
  figcaption span[style*="white-space:nowrap"] { display:inline-block!important; white-space:nowrap!important; vertical-align:baseline; }
  .atlas-figure figcaption strong { color:#16566f; }
  .figure-conditions, .figure-status { font-style:italic; }
  .figure-section { color:#16566f; text-decoration:none; white-space:nowrap; }
  .retained-interpretation { margin-top:4pt; }
  .retained-interpretation p { font-size:8.1pt; line-height:1.32; margin:0; }
  hr { border: 0; border-top: .5pt solid #b7ccd4; margin: 10pt 0; }
  .display-math:has(.panel-piece) {break-inside:auto;overflow:visible;padding:0;border:0;background:none;}
  .display-math > a.panel-piece {padding:5pt 8pt; border:.5pt solid #a9c4cc; background:#f2f7f8;break-inside:avoid;margin-top:3pt;}
  .panel-piece .equation-number {text-align:right;}
</style></head><body>
${chapters}
</body></html>`;
}

async function main() {
  if (process.argv.length !== 3) throw new Error("usage: node render_engine.js CONFIG.json");
  const config = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const playwright = require(config.playwrightCorePath);
  const metrics = {
    renderer: "TOME_PUBLICATION_CONTINUOUS_CHAPTER_V1",
    katexVersion: "0.16.22",
    chapters: [],
    paragraphs: 0,
    headings: 0,
    displayEquations: 0,
    inlineEquations: 0,
    tables: 0,
    tableRows: 0,
    listItems: 0,
    blockQuotes: 0,
    codeBlocks: 0,
    figures: 0,
    errors: [],
  };
  const flowBook = JSON.parse(fs.readFileSync(path.join(__dirname,'r10_flow.json'),'utf8'));
  const segments = JSON.parse(fs.readFileSync(path.join(__dirname,'display_segments.json'),'utf8'));
  const locations = JSON.parse(fs.readFileSync(path.join(__dirname,'corridor_bindings.json'),'utf8'));
  const rendered = [];
  for (const chapter of config.chapters) {
    const before = { ...metrics };
    const markdown = fs.readFileSync(chapter.path, "utf8");
    if (chapter.prepared) {
      const prepared=JSON.parse(fs.readFileSync(chapter.prepared,"utf8"));
      let body=prepared.html.replace(/<span data-math-token="(\d+)"><\/span>/g, (_, n) => {
        const m=prepared.math[Number(n)];
        if(chapter.id==='C19' && segments[n]){
          const group=segments[n];
          if(group.source!==m.source||!m.display)throw Error("Stale segment binding "+n);
          const target='https://locator.invalid/'+chapter.id+'/math/'+n;
          const parts=group.parts.map((s,i)=>{
            const html=renderMath(s,true,metrics,chapter.id+" flow "+n+"."+i);
            return '<a class="measure panel-piece" data-part="'+i+'" href="'+target+'">'+html+'</a>';
          });
          metrics.displayEquations-=parts.length-1;
          return '<div class="display-math">'+parts.join('')+'</div>';
        }
        let result;
        try { result=renderMath(m.source,m.display,metrics,`${chapter.id} math ${Number(n)+1}`); }
        catch(error) {
          if(!config.preflight) throw error;
          metrics.errors.push({chapter:chapter.id,ordinal:Number(n)+1,source:m.source,error:error.message});
          result="";
        }
        const tracked='<a class="measure" href="https://locator.invalid/'+chapter.id+'/math/'+n+'">'+result+'</a>';
        return m.display?`<div class="display-math">${tracked}</div>`:tracked;
      });
      body=body.replace(/aera-asset:\/([^"<>]+)/g,(_,asset)=>{
        const url=decodeURIComponent(asset);
        const p=/^assets\/repaired\/AERA-V(?:12-0107|32-0174)-r10\.svg$/.test(url)?
          path.resolve(__dirname,"volumes/render-art",path.basename(url)):path.resolve(__dirname,"..",url);
        return pathToFileURL(p).href;
      });
      const retainedStructure = value => ({
        images: (value.match(/<img\b/g)||[]).length,
        mathematicalSpans: (value.match(/class="katex"/g)||[]).length,
        equationLabels: (value.match(/class="equation-number"/g)||[]).length,
        headings: (value.match(/<h[1-6]\b/g)||[]).length
      });
      const structureBeforeCaptionCleanup = retainedStructure(body);
      // Match only a single caption element. Crossing its first closing tag
      // could otherwise erase intervening scientific paragraphs and figures.
      body=body.replace(/<figcaption[^>]*>(?:(?!<\/figcaption>)[\s\S])*<\/figcaption>(\s*<\/figure>\s*<p><em>Figure\s)/g,"$1");
      if (JSON.stringify(retainedStructure(body)) !== JSON.stringify(structureBeforeCaptionCleanup))
        throw new Error(`Caption cleanup removed scientific structure in ${chapter.id}`);
      body=body.replace(/<p>\s*(<div class="display-math">[\s\S]*?<\/div>)\s*<\/p>/g,"$1");
      metrics.headings += (body.match(/<h[1-6]\b/g)||[]).length;
      metrics.paragraphs += (body.match(/<p>/g)||[]).length;
      metrics.figures += (body.match(/<img\b/g)||[]).length;
      rendered.push(body);
    } else rendered.push(markdownToHtml(markdown, chapter, metrics));
    metrics.chapters.push({
      id: chapter.id,
      sourceBytes: Buffer.byteLength(markdown, "utf8"),
      paragraphs: metrics.paragraphs - before.paragraphs,
      headings: metrics.headings - before.headings,
      displayEquations: metrics.displayEquations - before.displayEquations,
      inlineEquations: metrics.inlineEquations - before.inlineEquations,
      tables: metrics.tables - before.tables,
      tableRows: metrics.tableRows - before.tableRows,
      listItems: metrics.listItems - before.listItems,
      codeBlocks: metrics.codeBlocks - before.codeBlocks,
      figures: metrics.figures - before.figures,
    });
  }
  if(config.preflight) {fs.writeFileSync(config.metricsPath, JSON.stringify(metrics,null,2));return;}
  const html = publicationHtml(config, rendered);
  fs.writeFileSync(config.htmlPath, html, "utf8");

  const browser = await playwright.chromium.launch({
    executablePath: config.browserExecutable,
    headless: true,
    args: ["--disable-gpu", "--allow-file-access-from-files", "--disable-extensions"],
  });
  try {
    const page = await browser.newPage({viewport:{width:Math.round((8.5-1.36)*96),height:1056}});
    page.setDefaultTimeout(180000);
    await page.route(/^https?:/, route => route.abort());
    await page.goto(pathToFileURL(config.htmlPath).href, { waitUntil: "load", timeout:180000 });
    const plan11=JSON.parse(fs.readFileSync(process.env.AERA_LAYOUT,'utf8'));
    const choices11=JSON.parse(process.env.AERA_TRIALS||'{}');
    metrics.boundaries=await page.evaluate(({flowBook,locations,plan11,choices11}) => {
      const chapter=document.querySelector(".chapter").dataset.chapterId;
      // Inline keys and scoped prose are measured in the private chapter PDF
      // only. Attach after parsing to preserve any nested expression locator.
      for (const item of document.querySelectorAll("span[data-key],span[data-occ]")) {
        const kind=item.hasAttribute("data-key")?"key":"occ";
        const a=document.createElement("a");
        a.className="measure";
        a.href="https://locator.invalid/"+chapter+"/"+kind+"/"+encodeURIComponent(item.dataset[kind]);
        if (!item.textContent && chapter==="C19" && kind==="occ") {
          const routes=locations;
          const [token,name,index]=routes[item.dataset.occ];
          const expression=item.parentElement.querySelector('a.measure[href$="/math/'+token+'"]');
          const targets=Array.from(expression.querySelectorAll('.katex-html .mord.mathrm')).filter(x=>x.textContent===name);
          const hit=targets[index];
          if(!hit || hit.childNodes.length!==1 || hit.firstChild.nodeType!==Node.TEXT_NODE)throw Error("Missing math identifier for "+item.dataset.occ);
          a.appendChild(hit.firstChild);hit.appendChild(a);
        } else {
          item.replaceWith(a);a.appendChild(item);
        }
      }
      for (const key of document.querySelectorAll("p.notation-key[data-key]")) {
        const a=document.createElement("a");a.className="measure key";
        a.href="https://locator.invalid/"+chapter+"/key/"+key.dataset.key;key.appendChild(a);
      }
      for (const fig of document.querySelectorAll(".atlas-figure[data-atlas-id]")) {
        const img=fig.querySelector("img");
        const a=document.createElement("a");a.className="measure";
        a.href="https://locator.invalid/"+chapter+"/figure/"+fig.dataset.atlasId;
        img.replaceWith(a);a.appendChild(img);
      }
      const spec=flowBook[chapter]||{};
      const style=(element,rules)=>{
        if(!element) throw Error('Missing r10 presentation target '+chapter);
        Object.assign(element.style,rules);
      };
      for(const [id,d] of Object.entries(spec.figures||{})){
        const fig=document.querySelector('figure[data-atlas-id="'+id+'"]');
        if(!fig)throw Error('Missing figure '+id);
        if(d.capGap!==undefined)style(fig.querySelector("figcaption"),{marginTop:d.capGap+"pt"});
        if(d.top!==undefined)style(fig,{marginTop:d.top+"pt"});
        if(d.bottom!==undefined)style(fig,{marginBottom:d.bottom+"pt"});
        if(d.width!==undefined)style(fig.querySelector('img'),{width:d.width+"pt",height:'auto'});
        if(d.pre)style(fig.previousElementSibling,d.pre);
      }
      const link=i=>document.querySelector('a.measure[href$="/math/'+i+'"]');
      for(const [key,index] of Object.entries(spec.keep||{})){
        const start=document.querySelector('p[data-key="'+key+'"]');
        const end=link(index);
        if(!start||!end)throw Error("Unmatched introduction "+key);
        const parents=node=>{const tree=[node];while(tree.at(-1).parentElement)tree.push(tree.at(-1).parentElement);return tree;};
        const a=parents(start),b=parents(end),parent=a.find(el=>b.includes(el));
        if(parent===start)continue;
        const first=a[a.indexOf(parent)-1],last=b[b.indexOf(parent)-1];
        if(first===last)continue;
        let p=first;
        while(p&&p!==last){
          p.style.breakAfter='avoid';
          p.style.breakInside='avoid';
          p=p.nextElementSibling;
        }
        if(p!==last)throw Error("Reversed introduction "+key);
        last.style.breakBefore='avoid';
        if(last.tagName==='P')last.style.breakInside='avoid';
      }
      for(const [selector,rules]of Object.entries(spec.local||{})){
        const found=document.querySelectorAll(selector);
        if(found.length!==1)throw Error("Missing local target "+selector);
        found.forEach(el=>style(el,rules));
      }
      // Track actual browser blocks, including a complete caption (not just the title).
      // Annotation-only overlays do not add characters, lines or destinations to the reader.
      const ledger=[], nodes=[];
      for(const el of document.querySelectorAll(".chapter :is(p,figcaption,h1,h2,h3,h4,h5,h6,.display-math,.atlas-figure)")){
        if(el.closest(".katex-display,.katex,table")||!el.textContent.trim()&&!el.matches(".atlas-figure"))continue;
        if(el.matches("p")&&el.closest("figure"))continue;
        const trace=el.matches(".display-math")?"D":el.matches("figure")?"F":el.matches("figcaption")?"C":el.matches("p.notation-key")?"K":el.tagName;
        const ordinal=ledger.length;
        const labels=Array.from(el.querySelectorAll("a.measure")).map(a=>a.href.split('/').pop());
        const token=trace==="F"||trace==="C"?el.closest("figure").dataset.atlasId:trace==="D"?labels[0]:el.id||el.dataset.key||"";
        const plain=trace==="D"||trace==="F"?"":Array.from(el.childNodes).map(t=>t.className==="measure"?"_":t.textContent).join("").trim().replace(/\s+/g," ");
        const stamp=trace+"|"+token+"|"+plain.slice(0,36)+"|"+plain.slice(-15)+"|"+labels.slice(0,2).join("/");
        const strong=trace==="P"&&el.children.length===1&&el.children[0].tagName==="STRONG"&&el.children[0].textContent===el.textContent;
        ledger.push({ordinal,kind:trace,key:token,strong,nextTag:el.nextElementSibling?.tagName||null,preview:plain.slice(0,110),tail:plain.slice(-60),stamp});
        nodes.push(el);
        if(trace==="D"||trace==="F")continue;
        if(getComputedStyle(el).position==="static") el.style.position="relative";
        const a=document.createElement("a");
        a.href="https://locator.invalid/"+chapter+"/block/"+ordinal;
        a.style.cssText="display:block;position:absolute;inset:0;color:inherit;text-decoration:none;pointer-events:none";
        el.appendChild(a);
      }
      const visited=new Set();
      for(const rule of spec.boundary||[]){
        const {ordinal,stamp,styles}=rule;
        if(visited.has(ordinal)||ledger[ordinal]?.stamp!==stamp)throw Error("Ambiguous or changed boundary "+chapter+" "+ordinal+" expected "+stamp+" found "+ledger[ordinal]?.stamp);
        visited.add(ordinal);style(nodes[ordinal],styles);
        ledger[ordinal].applied=styles;
        if(rule.nextList){
          const list=nodes[ordinal].nextElementSibling;
          if(!list||!["UL","OL"].includes(list.tagName))throw Error("Missing list at "+chapter+" "+ordinal);
          list.style.breakBefore="avoid";list.firstElementChild.style.breakInside="avoid";
        }
      }
      // Separate, non-reading print annotations for all fourteen approved list items.
      const checks={C17:["section-32-248",3],C19:["section-34-4",6],AtlasBecoming:["section-33-14",5]};
      if(checks[chapter]){
        const [key,count]=checks[chapter],head=document.getElementById(key);
        const list=chapter==="C17"?head.nextElementSibling.nextElementSibling:head.nextElementSibling;
        if(list.tagName!=="OL"||list.children.length!==count||list.nextElementSibling.tagName==="OL")throw Error("List length changed "+key);
        if(spec.bindLists){list.style.breakBefore="avoid";list.style.breakInside="avoid";}
        const index=ledger.find(t=>t.key===key);
        if(!index)throw Error("Unable to bind list heading "+key);
        index.listItems=[];
        for(const li of list.children){
          if(li.tagName!=="LI")throw Error("Malformed list at "+key);
          const n=index.listItems.length+1;
          index.listItems.push({n,wording:li.innerText,tokens:Array.from(li.querySelectorAll('a.measure[href*="/math/"]')).map(a=>Number(a.href.split("/").pop()))});
          if(spec.bindLists){li.style.breakInside="avoid";if(n<count)li.style.breakAfter="avoid";if(n>1)li.style.breakBefore="avoid";}
          li.style.position="relative";
          const a=document.createElement("a");
          a.href="https://locator.invalid/"+chapter+"/listitem/"+key+"-"+n;
          a.style.cssText="display:block;position:absolute;inset:0;color:inherit;text-decoration:none;pointer-events:none";
          li.appendChild(a);
        }
      }
// Browser hook after binding the existing ledger and before the atomic wrappers.
{
  const {B,s,lists,tails,sites}=plan11, opt=choices11;
  const own=k=>k.split(':')[0]===chapter;
  const node=k=>{
    const p=B[k];
    if(!own(k)||!p||ledger[p.i]?.stamp!==p.stamp)throw Error('Rebind '+k);
    return nodes[p.i];
  };
  const keep=arr=>arr.forEach((v,i)=>{
    v.style.breakInside='avoid';
    if(i)v.style.breakBefore='avoid';
    if(i+1<arr.length)v.style.breakAfter='avoid';
  });
  const enabled=k=>opt[k]!=='restore';
  for(const t of lists){
    if(!own(t.range[0])||!enabled(t.id))continue;
    const a=t.range.map(node),h=a[0];
    let items,lead,end=[];
    if(t.after){
      const b=node(t.after),g=b.nextElementSibling;
      if(g?.tagName!==t.mode)throw Error(t.id+' list structure');
      items=Array.from(g.children);
      if(items.some(i=>i.tagName!=='LI'))throw Error(t.id+' invalid children');
      lead=a.slice(0,a.indexOf(b)+1);end=a.filter(v=>!lead.includes(v)&&!g.contains(v));
      keep(lead);b.style.breakAfter='avoid';g.style.breakBefore='avoid';
      if(opt[t.id]!=='balance')g.style.breakInside='avoid';
      if(end.length){g.style.breakAfter='avoid';keep(end);end[0].style.breakBefore='avoid';}
    }else{
      lead=a.slice(0,1+t.header_rows);items=a.slice(lead.length);
    }
    if(items.length!==t.entries)throw Error(t.id+' wrong length');
    if(opt[t.id]==='balance'&&items.length>=4){
      keep(lead.concat(items.slice(0,2)));keep(items.slice(-2).concat(end));
      items.forEach(v=>v.style.breakInside='avoid');
    }else keep(lead.concat(items,end));
    // Populate the raw ledger for private PDF item measurement without changing body text.
    ledger[B[t.range[0]].i].r11list={id:t.id,count:items.length,mode:t.mode};
  }
  for(const k of new Set(s.edges.map(e=>e.paragraph))){
    if(!own(k))continue;
    const v=node(k);
    v.style.paddingTop=(parseFloat(getComputedStyle(v).paddingTop)*.75+1)+'pt';
    v.style.breakInside='avoid';
  }
  for(const q of s.borders){
    if(!own(q.start)||!enabled(q.id))continue;
    const v=node(q.start);
    if(!v.matches('.notation-key'))throw Error('Expected key '+q.id);
    // Keep exact box width and text offsets. Inset the painted stripe at both ends.
    const css=getComputedStyle(v),color=css.borderLeftColor,w=css.borderLeftWidth;
    v.style.backgroundImage='linear-gradient('+color+','+color+')';
    v.style.backgroundOrigin='border-box';v.style.backgroundClip='border-box';
    v.style.backgroundRepeat='no-repeat';v.style.backgroundPosition='left center';
    v.style.backgroundSize=w+' calc(100% - 2pt)';v.style.borderLeftColor='transparent';
  }
  if(chapter==='C19'){
    const [head,intro]=s.phase.map(node),table=intro.nextElementSibling;
    if(head.id!=='section-34-439'||!table.matches('table.scientific-table'))throw Error('Phase plane changed');
    const cells=Array.from(table.querySelectorAll('th,td'));
    const expected=['Resolution / Bandwidth','Low bandwidth','High bandwidth','High resolution','stabilized / saturated','structured / generative','Low resolution','inaccessible / constrained','latent / high-potential'];
    if(cells.length!==9||cells.some((v,j)=>v.textContent.trim().replace(/\s+/g,' ')!==expected[j]))throw Error('Phase plane cells');
    style(table,{fontSize:'9.15pt',lineHeight:'1.32',tableLayout:'fixed',width:'100%'});
    cells.forEach(v=>style(v,{padding:'4pt',whiteSpace:'normal',overflowWrap:'normal',wordBreak:'normal'}));
    keep([head,intro,table]);
    const [h,j,d]=s.architecture.map(node),parts=Array.from(d.querySelectorAll(':scope > a.panel-piece'));
    if(parts.length!==3||node(s.guard349).querySelectorAll(':scope > a.panel-piece').length!==6)throw Error('Segment count');
    keep([node(s.guard349)]);
    if(opt.architecture==='continue'){
      keep([h,j]);j.style.breakAfter='avoid';parts[1].style.breakAfter='avoid';
      // In this alternative verify that the break actually precedes part 3.
      parts[1].style.breakAfter='page';parts[2].style.breakBefore='page';
      const css=document.createElement('style');
      parts[2].classList.add('continued11');
      css.textContent='.continued11::before{content:"Transduction architecture, continued";display:block;font:italic 9pt Arial;margin:0 0 4pt;}';
      document.head.appendChild(css);
    }else keep([h,j,d]);
  }
  for(const t of tails){
    if(!own(t.range[0])||!opt[t.id]||!enabled(t.id))continue;
    const a=t.range.map(node);
    if(t.id==='TAIL-C12'){
      // Heading, scope, setup, display and conclusion, after the intact figure.
      keep(a.slice(-5));a.at(-1).style.orphans='4';a.at(-1).style.widows='4';
    }else{
      keep(a.filter(v=>!v.matches('figcaption')));
      if(t.id==='TAIL-References')keep([a[0],a[0].nextElementSibling,a[1],a[2]]);
    }
    if(opt[t.id]==='balance'){
      const prev=t.before.map(node).filter(v=>v.matches('p:not(.notation-key),h2,h3'));
      if(prev.length)keep(prev.slice(-2).concat(a[0]));
    }
  }
  for(const r of sites){
    if(opt[r.id]!=='compact'||!own(r.intact[0])||r.scope==='Independent chapter opening')continue;
    const a=node(r.intact[0]),mt=parseFloat(getComputedStyle(a).marginTop)*.75;
    if(mt>4)a.style.marginTop=Math.max(4,mt-2)+'pt';
    else{
      const b=node(r.prior.at(-1)),mb=parseFloat(getComputedStyle(b).marginBottom)*.75;
      if(mb>4&&b.matches('p:not(.notation-key)'))b.style.marginBottom=Math.max(4,mb-2)+'pt';
      else throw Error('No safe margin trial for '+r.id+' – compare neighboring line reflow');
    }
  }
}

      // A Chromium print fragment may discard adjacent break-before/after rules.
      // Carry only monitored, physically short reading units as atomic rows.
      for (const {first,last,start,end,withList} of (spec.readingUnits||[])) {
        if(ledger[first].stamp!==start || ledger[last].stamp!==end) throw Error('Stale reading unit: '+chapter+'/'+first);
        let a=nodes[first], b=nodes[last];
        if(withList){b=b.nextElementSibling;if(!b||b.tagName!=="OL")throw Error("Missing ordered list");}
        const ancestry=x=>{let out=[]; for(let n=x;n;n=n.parentNode) out.push(n); return out};
        let p=ancestry(a.parentNode).find(n=>ancestry(b.parentNode).includes(n));
        while(a.parentNode!==p)a=a.parentNode;
        while(b.parentNode!==p)b=b.parentNode;
        if (p!==b.parentNode) throw Error('Nonlocal reading unit: '+chapter+'/'+first);
        const w=document.createElement('div'), t=document.createElement('div');
        w.className='reading-unit';
        w.style.cssText='break-inside:avoid; line-height:0;';
        t.style.cssText='display:inline-block;width:100%;vertical-align:top;line-height:1.43;';
        w.style.marginTop=getComputedStyle(a).marginTop;w.style.marginBottom=getComputedStyle(b).marginBottom;
        w.style.breakBefore=getComputedStyle(a).breakBefore;w.style.breakAfter=getComputedStyle(b).breakAfter;
        a.style.marginTop='0'; b.style.marginBottom='0';
        p.insertBefore(w,a);w.appendChild(t);
        for(let x=a;;){const y=x.nextSibling;t.appendChild(x);if(x===b)break;x=y;}
        if (t.getBoundingClientRect().height>850) throw Error('Unfit reading unit '+chapter+'/'+first);
      }
      for(let i=0;i<ledger.length;i++){
        const c=getComputedStyle(nodes[i]);
        ledger[i].marginPt=[parseFloat(c.marginTop)*.75,parseFloat(c.marginBottom)*.75];
      }
      return ledger;
    },{flowBook,locations,plan11,choices11});
    await page.evaluate(() => document.fonts.ready);
    metrics.images=await page.evaluate(()=>Array.from(document.images).map(x=>({source:x.getAttribute('src'),loaded:x.complete&&x.naturalWidth>0,width:x.naturalWidth,height:x.naturalHeight})));
    if(metrics.images.some(x=>!x.loaded))throw new Error(`Unloaded publication image: ${JSON.stringify(metrics.images.filter(x=>!x.loaded))}`);
    const failures = await page.locator(".katex-error").count();
    if (failures) throw new Error(`reader-facing HTML contains ${failures} KaTeX error node(s)`);
    const mathLayout = await page.evaluate(() => {
      const scaled = [];
      const remainingOverflow = [];
      const blocks = Array.from(document.querySelectorAll(".display-math"));
      blocks.forEach((block, ordinal) => {
        const math = block.querySelector(".katex-display > .katex");
        if (!math) return;
        const inspect = () => {
          const mathRect = math.getBoundingClientRect();
          const bases = Array.from(math.querySelectorAll(".katex-html .base"));
          const baseRects = bases.map((node) => node.getBoundingClientRect()).filter((rect) => rect.width > 0);
          const contentLeft = baseRects.length ? Math.min(...baseRects.map((rect) => rect.left)) : mathRect.left;
          const contentRight = baseRects.length ? Math.max(...baseRects.map((rect) => rect.right)) : mathRect.right;
          const tag = math.querySelector(".katex-html .tag");
          const tagRect = tag ? tag.getBoundingClientRect() : null;
          const contentWidth = contentRight - contentLeft;
          const tagWidth = tagRect ? tagRect.width : 0;
          return {
            available: math.clientWidth,
            scrollWidth: math.scrollWidth,
            leftOverflow: contentLeft < mathRect.left - 0.5,
            rightOverflow: contentRight > mathRect.right + 0.5,
            tagCollision: Boolean(tagRect && contentRight > tagRect.left - 6),
            tagReserveCollision: Boolean(tagRect && contentWidth + 2 * (tagWidth + 8) > math.clientWidth),
            contentWidth,
            tagWidth,
          };
        };
        const initial = inspect();
        let scale = 1;
        let state = initial;
        while ((state.scrollWidth > state.available + 0.5 || state.leftOverflow || state.rightOverflow || state.tagCollision || state.tagReserveCollision) && scale > 0.98) {
          scale = Math.max(0.98, scale * 0.98);
          math.style.fontSize = `${scale}em`;
          state = inspect();
        }
        if (scale < 1) {
          scaled.push({ ordinal: ordinal + 1, scale, initial, final: state });
        }
        if (state.scrollWidth > state.available + 0.5 || state.leftOverflow || state.rightOverflow || state.tagCollision || state.tagReserveCollision) {
          remainingOverflow.push({ ordinal: ordinal + 1, scale, state });
        }
      });
      const tags=[],panels=[];
      for (const block of blocks) {
        const t=block.querySelector('.equation-number');
        const link=block.querySelector('a.measure');const token=Number(link.href.split('/').pop());
        const w=block.getBoundingClientRect();
        const k=block.querySelector('.katex-display,.mathematical-prose').getBoundingClientRect();
        const margin=t? (t.getBoundingClientRect().top-k.bottom)*.75 : null;
        if (t) tags.push({id:t.innerText,token,margin,clear:margin>0});
        panels.push({token,width:w.width*.75,height:w.height*.75,spill:Math.max(0,block.scrollWidth-block.clientWidth),tag:t?.innerText});
      }
      const fragments=Array.from(document.querySelectorAll('.panel-piece')).map(el=>{
        const b=el.getBoundingClientRect();
        const bases=Array.from(el.querySelectorAll('.katex-html .base')).map(x=>x.getBoundingClientRect());
        const ok=bases.every(x=>x.left>=b.left-.5&&x.right<=b.right+.5)&&el.scrollWidth<=el.clientWidth+1&&b.height<917;
        if(!ok)remainingOverflow.push({fragment:el.dataset.part,target:el.href});
        return {segment:el.dataset.part,target:el.href,height:b.height*.75,ok};
      });
      return { checked: blocks.length, scaled, remainingOverflow, tags, panels, fragments };
    });
    metrics.mathLayout = mathLayout;
    // The panel checks above are display-specific. Check the other reading
    // blocks too, including the new inline names and caption fragments.
    metrics.proseLayout = await page.evaluate(() => {
      const root=document.querySelector(".chapter").getBoundingClientRect();
      const blocks=document.querySelectorAll("p,li,figcaption,h1,h2,h3,h4,h5,h6,td,th,pre");
      const flags=[];
      blocks.forEach((block,ordinal)=>{
        const spill=block.scrollWidth-block.clientWidth;
        const r=block.getBoundingClientRect();
        if(spill<=1 && r.left>=root.left-1 && r.right<=root.right+1)return;
        flags.push({ordinal,kind:block.tagName,spill,preview:block.innerText.slice(0,130),
                    left:r.left-root.left,right:r.right-root.right});
      });
      return {checked:blocks.length,flags};
    });
    metrics.figureLayout = await page.evaluate(() => Array.from(document.querySelectorAll('.atlas-figure')).map(f=>{
      const r=f.getBoundingClientRect(), im=f.querySelector('img').getBoundingClientRect(), cap=f.querySelector('figcaption').getBoundingClientRect();
      return {id:f.dataset.atlasId,width_pt:r.width*.75,height_pt:r.height*.75,image_width_pt:im.width*.75,image_height_pt:im.height*.75,caption_height_pt:cap.height*.75,
       horizontalOverflow:im.left<r.left-.5||im.right>r.right+.5, exceedsPageHeight:r.height*.75>680};
    }));
    fs.writeFileSync(config.metricsPath, JSON.stringify(metrics, null, 2) + "\n", "utf8");
    if (config.measureOnly) return;
    if (mathLayout.remainingOverflow.length) {
      throw new Error(`display mathematics still overflows after width fitting: ${JSON.stringify(mathLayout.remainingOverflow)}`);
    }
    await page.pdf({
      path: config.pdfPath,
      timeout: 600000,
      format: "Letter",
      printBackground: true,
      preferCSSPageSize: true,
      displayHeaderFooter: true,
      margin: { top: "0.67in", right: "0.68in", bottom: "0.72in", left: "0.68in" },
      headerTemplate: `<div style="width:100%;font-family:Arial,sans-serif;font-size:7.2px;color:#607783;padding:0 0.68in;border-bottom:0.5px solid #b7ccd4;"><span>${escapeHtml(config.headerText)}</span></div>`,
      // Continuous pagination is written once by the master assembler.
      // Do not leave concealed volume-local page numbers in PDF text.
      footerTemplate: `<div></div>`,
    });
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error.stack || String(error));
  process.exit(1);
});
