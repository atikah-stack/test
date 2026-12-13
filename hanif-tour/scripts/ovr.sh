cd "$(dirname "$0")"; VAR=${VAR:-B}; OV=ovf$VAR; export PLAN=plan_h$VAR.json; rm -rf $OV; mkdir -p $OV; N=$(python3 -c "import json;print(json.load(open('$PLAN'))['frames'])"); Q=$(( (N+3)/4 ))
for i in 0 1 2 3; do node ovr_h.js $OV $((i*Q)) $(( (i+1)*Q < N ? (i+1)*Q : N )) & done; wait; ls $OV/*.png | wc -l
