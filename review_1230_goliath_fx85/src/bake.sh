# usage: bash bake.sh <배율> <출력 폴더> [줄인 프레임 폴더]   생성 0. 배율 1이면 지금 게임의 13종과 픽셀까지 같아야 함
export PYTHONPATH=C:/GameDev/BeltScrollGame/art_preview/vfx/tools PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 GOL_S=$1 GOL_MS=C:/GameDev/BeltScrollGame/art_preview/enemy_v2/_wip/goliath_v5/fin
export GOL_FIN=${3:-$GOL_MS}; H=$(cd "$(dirname "$0")" && pwd -W); O=$2; mkdir -p $O
(python $H/goliath_v5_fx.py $O/a > $O/a.log 2>&1 && python $H/goliath_v5_body_fx.py $O/a $O/b > $O/b.log 2>&1) &
python $H/goliath_jet_fx.py $O/j > $O/j.log 2>&1 &
python $H/goliath_land_fx.py $O/l > $O/l.log 2>&1 &
wait; grep -lE 'Error|Traceback' $O/*.log
