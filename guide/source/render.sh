#!/bin/zsh
# Bakes each page's background to a JPEG, then prints the guide with live text on top.
set -e
cd "$(dirname "$0")"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
N=$(cat pagecount.txt)
mkdir -p bg
for ((i = 0; i < N; i++)); do
  n=$(printf "%02d" $((i + 1)))
  "$C" --headless=new --hide-scrollbars --window-size=1600,900 --force-device-scale-factor=1.25 \
    --virtual-time-budget=8000 --screenshot="bg/page-$n.png" "file://$PWD/guide.html?mode=bg&page=$i" 2>/dev/null
  sips -s format jpeg -s formatOptions 68 "bg/page-$n.png" --out "bg/page-$n.jpg" >/dev/null
  rm "bg/page-$n.png"
done
OUT=../how-to-get-ai-to-recommend-your-brand.pdf
"$C" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=20000 \
  --print-to-pdf="$OUT" "file://$PWD/guide.html" 2>/dev/null
ls -la "$OUT"
