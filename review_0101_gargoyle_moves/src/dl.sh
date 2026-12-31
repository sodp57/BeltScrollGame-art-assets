# dl.sh <name> <job> <n>
mkdir -p raw/$1; for i in $(seq 0 $(($3-1))); do for t in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do c=$(curl -s -o raw/$1/$(printf %02d $i).png -w '%{http_code}' "https://api.pixellab.ai/mcp/images/$2/download?index=$i"); [ "$c" = 200 ] && break; sleep 15; done; echo -n "$i:$c "; done; echo
