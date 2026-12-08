#!/bin/bash
cd "$(dirname "$0")"
rm -f ../prev/*.mp4
python3 render_az.py ../prev/P2_tangga_split-level.mp4 113.5 122.0 > /dev/null &
python3 render_az.py ../prev/P3_bilik-air-1_cermin.mp4 147.5 159.0 > /dev/null &
python3 render_az.py ../prev/P4_penutup_tanpa-harga.mp4 158.5 169.08 > /dev/null &
python3 render_az.py ../prev/P5_banding_grade-stabil.mp4 36.5 54.0 --compare --nogfx > /dev/null &
wait
python3 render_az.py ../prev/P1_pembukaan_0-31s.mp4 0 31
ls -la ../prev/*.mp4
