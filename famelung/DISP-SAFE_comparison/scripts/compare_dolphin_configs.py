#!/usr/bin/env python3
"""Print the dolphin parameters that differ between the SAFE run and the DISP-S1 product. usage (in scripts/): compare_dolphin_configs.py Colima HawaiiPuna Popo HawaiiKilauea"""
import yaml, sys
SKIP = ('cslc_file_list','work_directory','output_options.bounds','mask_file','input_options.wavelength','creation_time','log_file','correction_options.geometry_files','correction_options.dem_file','correction_options.troposphere_files','correction_options.ionosphere_files','amplitude_dispersion_files','amplitude_mean_files','layover_shadow_mask_files','timeseries_options.reference_point','output_options.epsg','output_options.extra_reference_date')
def flat(d, p=''):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items(): out.update(flat(v, f'{p}.{k}' if p else k))
    else: out[p] = d
    return out
areas = sys.argv[1:]
rows = {}
for a in areas:
    s = flat(yaml.safe_load(open(f'../configs/{a}_SAFE_dolphin_config.yaml'))); d = flat(yaml.safe_load(open(f'../configs/{a}_DISP-S1_dolphin_workflow_config.yaml')))
    for k in sorted(set(s) | set(d)):
        if any(x in k for x in SKIP): continue
        sv, dv = s.get(k, '<absent>'), d.get(k, '<absent>')
        if isinstance(sv, list) and len(sv) > 6: sv = f'list[{len(sv)}]'
        if isinstance(dv, list) and len(dv) > 6: dv = f'list[{len(dv)}]'
        if str(sv) != str(dv): rows.setdefault(k, {})[a] = (sv, dv)
for k, v in rows.items():
    print(k, ' | '.join(f'{a}: SAFE={sv} DISP={dv}' for a, (sv, dv) in v.items()))
