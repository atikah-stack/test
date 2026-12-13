cd "$(dirname "$0")"; rm -rf ovf; mkdir -p ovf; N=$(python3 -c "import json;print(json.load(open('plan_h.json'))['frames'])"); Q=$(( (N+3)/4 ))
for i in 0 1 2 3; do node ovr_h.js ovf $((i*Q)) $(( (i+1)*Q < N ? (i+1)*Q : N )) & done; wait; ls ovf/*.png | wc -l
