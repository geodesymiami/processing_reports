#!/bin/bash
cd /scratch/05861/tg851601/TamboraSenA83
export PATH=/scratch/05861/tg851601/code/minsar/tools/miniforge3/envs/minsar/bin:$PATH
R() { python -I $PWD/sarvey_scripts/run_sarvey_p2.py $PWD large_ps_sb3_c80_g0_p1 "$@"; }
B=large_ps_sb3_c80_g0_p2
PL='phase_linking.use_phase_linking_results=true'
IP='phase_linking.inverted_path="../inverted_large/"'
R ${B}c80pl_aps 0 4 "$PL" "$IP" > p2_large_A.out 2>&1 &
( R ${B}c70pl_aps 0 4 "$PL" "$IP" filtering.coherence_p2=0.7; R ${B}c70pl_noaps 0 4 "$PL" "$IP" filtering.coherence_p2=0.7 filtering.apply_aps_filtering=false ) > p2_large_B.out 2>&1 &
wait
