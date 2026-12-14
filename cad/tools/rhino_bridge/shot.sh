#!/bin/bash
# usage: shot.sh SHOT OUT SIZE SAMPLES TRANSP SETTLE [KEY FILL RIM]
R="/Users/cassiuspalacio/Documents/UC Berkeley TDF/PhysComp/Ambient Display/tdf-ambient-display/cad"
cd /private/tmp/claude-501/s/555343122385/scratchpad/rh
sed -e "s#__SHOT__#$1#g" -e "s#__OUT__#$2#" -e "s#__SIZE__#$3#g" -e "s#__SAMPLES__#$4#" -e "s#__TRANSP__#$5#" -e "s#__SETTLE__#$6#" \
    -e "s#__KEY__#${7:-1.0}#" -e "s#__FILL__#${8:-0.45}#" -e "s#__RIM__#${9:-0.8}#" -e "s#__SKY__#${SKY:-True}#" "$R/tools/rhino_studio_shots.py" > shot_run.py
python3 rh.py py shot_run.py | grep -o "shot[^n]*s.\|rror[^\"]*" | head -3
