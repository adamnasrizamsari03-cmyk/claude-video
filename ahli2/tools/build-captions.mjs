// Builds compositions/captions.html from captions.json ([start, end, text] in seconds).
import fs from "node:fs";
import path from "node:path";
const dir = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const cues = JSON.parse(fs.readFileSync(path.join(dir, "captions.json"), "utf8"));
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const groups = cues.map(([s, e, t], i) => {
  const id = `cap-${String(i + 1).padStart(2, "0")}`;
  return `    <div id="${id}" class="cap clip" data-start="${s}" data-duration="${+(e - s).toFixed(2)}"><span id="${id}-t" class="cap-t">${esc(t)}</span></div>`;
}).join("\n");
const tweens = cues.map(([s], i) => {
  const id = `cap-${String(i + 1).padStart(2, "0")}-t`;
  return `    tl.fromTo("#${id}", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.18, ease: "power2.out" }, ${s});`;
}).join("\n");
const html = `<template>
  <style>
    @font-face { font-family: "Cairo"; font-weight: 800; src: url("assets/fonts/cairo-arabic-800-normal.woff2") format("woff2"); }
    #root { position: absolute; inset: 0; direction: rtl; }
    .cap { position: absolute; left: 192px; right: 192px; bottom: 64px; text-align: center; }
    .cap-t { display: inline-block; max-width: 1536px; font-family: "Cairo"; font-weight: 800; font-size: 44px; line-height: 1.45; color: #fffaf0; background: rgba(31,27,22,0.86); padding: 6px 30px 10px; border-radius: 10px; }
  </style>
  <div id="root" data-composition-id="captions" data-width="1920" data-height="1080">
${groups}
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
${tweens}
    window.__timelines["captions"] = tl;
  </script>
</template>
`;
fs.writeFileSync(path.join(dir, "compositions", "captions.html"), html);
console.log(`wrote ${cues.length} caption groups`);
