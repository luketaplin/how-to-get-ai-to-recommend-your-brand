#!/bin/zsh
# Screenshots every page in live mode and makes 2x2 contact sheets in the given folder.
cd "$(dirname "$0")"; S="$1"; mkdir -p "$S"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; N=$(cat pagecount.txt)
for ((i = 0; i < N; i++)); do "$C" --headless=new --hide-scrollbars --window-size=1600,900 --virtual-time-budget=6000 --screenshot="$S/p$(printf %02d $i).png" "file://$PWD/guide.html?mode=live&page=$i" 2>/dev/null; done
for ((k = 0; k * 4 < N; k++)); do
  h="<body style='margin:0;display:grid;grid-template-columns:800px 800px;background:#888'>"
  for j in 0 1 2 3; do i=$((k*4+j)); (( i < N )) && h="$h<img src='p$(printf %02d $i).png' style='width:800px;height:450px;display:block'>"; done
  echo "$h</body>" > "$S/sheet$k.html"
  "$C" --headless=new --hide-scrollbars --window-size=1600,900 --virtual-time-budget=2000 --screenshot="$S/sheet$k.png" "file://$S/sheet$k.html" 2>/dev/null
done
ls "$S" | grep -c sheet
