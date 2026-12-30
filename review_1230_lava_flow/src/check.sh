# check.sh <이름> <장 수> <x칸> [on|off = 프레임 시간]
timeout 60 /c/Godot/Godot_v4.7.2-stable_win64_console.exe --path 'C:\temp\bsg_leaf' $([ -z "$4" ] && echo --fixed-fps 15) --disable-vsync --audio-driver Dummy C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_flow/src/check_game.tscn -- C:/temp/lavafx/$1 $2 $3 $4 > C:/temp/lavafx/$1.log 2>&1
echo "$1 exit $? $(ls /c/temp/lavafx/$1 | wc -l)"; grep -E "^SHOT|^PERF|^OFF|SCRIPT ERROR|SHADER ERROR|lava_|Parse" /c/temp/lavafx/$1.log | grep -v "\[" | head -8
