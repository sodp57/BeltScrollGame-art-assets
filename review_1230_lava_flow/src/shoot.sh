# 사본 게임에서 찍기: shoot.sh <이름> <장면> <속도> <장 수>
timeout 60 /c/Godot/Godot_v4.7.2-stable_win64_console.exe --path 'C:\temp\bsg_map' --fixed-fps 15 --disable-vsync --audio-driver Dummy C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_flow/src/prev_lava.tscn -- C:/temp/lavafx/$1 $2 $3 $4 > C:/temp/lavafx/$1.log 2>&1
echo "$1 exit $? $(ls /c/temp/lavafx/$1 | wc -l)"; grep -E "^SHOT|SCRIPT ERROR|SHADER ERROR|prev_lava|Parse" /c/temp/lavafx/$1.log | head -6
