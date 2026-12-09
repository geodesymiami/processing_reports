#!/bin/bash
# Ingest + upload each remaining large run once its sarvey log says the last step finished.
cd /scratch/05861/tg851601/TamboraSenA83
declare -A todo=([large_ds_sb3_c50_g0_mpl70s20_p1]="2 p1_ts.h5" [large_ps_sb3_c80_g0_p2c80_aps]="4 p2" [large_ps_sb3_c80_g0_p2c80pl_aps]="4 p2" [large_ps_sb3_c80_g0_p2c70pl_aps]="4 p2" [large_ps_sb3_c80_g0_p2c70pl_noaps]="4 p2")
while ((${#todo[@]})); do
    for t in "${!todo[@]}"; do
        read step h5 <<< "${todo[$t]}"
        log=$(ls sarvey/sarvey_run_${t}_0_$step.log 2>/dev/null) || continue
        if grep -q "Finished step $step" $log; then
            [[ $h5 == p2 ]] && h5=$(cd sarvey/outputs_$t && ls p2_coh*_ts.h5)
            sarvey_scripts/ingest_upload.bash $t $h5
            unset "todo[$t]"
        elif ! pgrep -f "config_$t.json" >/dev/null && ! pgrep -f run_large_p2.bash >/dev/null && ! pgrep -f "config_${t}" >/dev/null; then
            echo "$t FAILED or not running"; unset "todo[$t]"
        fi
    done
    sleep 60
done
echo ALL DONE
