#!/bin/bash
cd /private/tmp/claude-501/s/555343122385/scratchpad/rh
R="/Users/cassiuspalacio/Documents/UC Berkeley TDF/PhysComp/Ambient Display/tdf-ambient-display/cad"
OUT="/Users/cassiuspalacio/Documents/UC Berkeley TDF/PhysComp/Ambient Display/tdf-ambient-display/cad/renders/studio"; export SKY=True; L="0.6 0.15 0.5"
pins() { sed -e "s#__TEX__#$R/rhino/tex#" -e "s#__THETA__#$1#" -e "s#__MODE__#pins#" "$R/tools/rhino_exterior.py" > runf.py; python3 rh.py py runf.py >/dev/null; }
python3 rh.py py "$R/tools/rhino_studio_env.py" >/dev/null
pins 40
for s in hero closeup side top; do echo $s; ./shot.sh $s "$OUT/raw_v07_$s.png" 3000 320 0 20 $L; done
for th in 0 30 60 90; do pins $th; echo elev $th; ./shot.sh elevation "$OUT/frames/v07_elevation_diag_theta$(printf %03d $th).png" 2400 320 1 12 $L; done
for th in 0 90 180 270; do pins $th; echo hero $th; ./shot.sh hero "$OUT/frames/v07_hero_theta$(printf %03d $th).png" 2000 256 0 12 $L; done
pins 40
python3 "$R/tools/compose_studio.py" v07
echo FINAL_DONE
