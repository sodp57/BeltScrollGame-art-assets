# run.sh <씬> <로그> [인자..] : 스크립트 오류가 나면 바로 끝낸다(내가 띄운 것만)
s=$1; l=$2; shift 2
timeout 280 /c/Godot/Godot_v4.7.2-stable_win64_console.exe --path 'C:\temp\bsg_map' --fixed-fps 30 --audio-driver Dummy C:/temp/s6q52/$s -- "$@" > $l 2>&1 & P=$!
while kill -0 $P 2>/dev/null; do grep -q "SCRIPT ERROR.*\|Parse Error" $l && grep -q 's6q52/' $l && { sleep 1; kill $P; break; }; sleep 1; done; wait $P 2>/dev/null
