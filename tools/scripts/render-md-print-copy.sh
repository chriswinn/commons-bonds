#!/usr/bin/env bash
# render-md-print-copy.sh — printable copy of an internal .md report (tables included).
# Added 2026-12-03 for the cases-first appendix build, so the builder does not live in a
# session scratchpad. Writes <name>.html beside the .md (tracked) and <name>.pdf (git-ignored).
#   tools/scripts/render-md-print-copy.sh <report.md> [--landscape]
set -euo pipefail
in="$1"; base="${in%.md}"; here="$(cd "$(dirname "$0")" && pwd)"
size="Letter"; [ "${2:-}" = "--landscape" ] && size="Letter landscape"
css="$(mktemp --suffix=.html)"
cat > "$css" <<EOF
<style>
@page{size:${size}}
body{font-family:Georgia,serif;font-size:10pt;line-height:1.38;color:#111;margin:0;max-width:none}
h1{font-size:17pt;margin:0 0 4pt}
h2{font-size:12.5pt;border-bottom:1px solid #777;margin:16pt 0 5pt;padding-bottom:2pt;break-after:avoid}
p{margin:4pt 0}
table{border-collapse:collapse;width:100%;font-size:8.3pt;margin:4pt 0}
td,th{border:1px solid #999;padding:3pt 4pt;vertical-align:top;text-align:left}
th{background:#eee}
tr{break-inside:avoid}
code{font-size:8pt;word-break:break-all}
ul,ol{margin:4pt 0;padding-left:16pt}
li{margin:2pt 0}
</style>
EOF
title="$(grep -m1 '^# ' "$in" | sed 's/^# //')"
pandoc "$in" -f gfm -t html5 -s --metadata title="$title" -H "$css" -o "$base.html"
# pandoc's standalone template prints the title block; the report already opens with its own h1.
sed -i '/<header id="title-block-header">/,/<\/header>/d' "$base.html"
node -e '
const {chromium}=require("playwright");const path=require("path");
(async()=>{const [i,o,land]=process.argv.slice(1);const b=await chromium.launch();const p=await b.newPage();
await p.goto("file://"+path.resolve(i));
await p.pdf({path:o,format:"Letter",landscape:land==="1",printBackground:true,
margin:{top:"0.6in",bottom:"0.7in",left:"0.5in",right:"0.5in"},displayHeaderFooter:true,headerTemplate:"<span></span>",
footerTemplate:"<div style=\"width:100%;text-align:center;font-family:Georgia,serif;font-size:9px;color:#555;\"><span class=\"pageNumber\"></span></div>"});
await b.close();})();' "$base.html" "$base.pdf" "$([ "${2:-}" = "--landscape" ] && echo 1 || echo 0)"
rm -f "$css"
echo "wrote $base.html and $base.pdf"
