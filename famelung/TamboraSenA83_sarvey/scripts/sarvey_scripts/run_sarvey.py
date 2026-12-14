"""Create sarvey/config_<tag>.json in the project dir and run the given steps."""
import os, re, subprocess, sys, time
proj, tag, inputs, net, coh, grid, mask, start, stop = sys.argv[1:10]
base = open('/scratch/05861/tg851601/TamboraSenD134/sarvey/config.json').read()
def sub(key, val, text, section=None):
    pat = r'(%s: )[^,\n]*' % key
    if section:
        i = text.index(section + ': {'); j = text.index('},', i)
        return text[:i] + re.sub(pat, r'\g<1>' + val, text[i:j], count=1) + text[j:]
    return re.sub(pat, r'\g<1>' + val, text, count=1)
c = sub('input_path', '"../%s/"' % inputs, base)
c = sub('output_path', '"outputs_%s/"' % tag, c)
c = sub('ifg_network_type', '"%s"' % net, c)
c = sub('coherence_p1', coh, c)
c = sub('grid_size', grid, c, 'consistency_check')
c = sub('mask_p1_file', '"%s"' % mask, c)
c = c.replace('        arc_unwrapping_coherence: 0.6,\n        min_num_arc', '        point_median_coherence: 0.6,\n        arc_unwrapping_coherence: 0.6,\n        min_num_arc')
d = os.path.join(proj, 'sarvey'); os.makedirs(d, exist_ok=True)
cfg = 'config_%s.json' % tag
open(os.path.join(d, cfg), 'w').write(c)
t = time.time()
with open(os.path.join(d, 'sarvey_run_%s_%s_%s.log' % (tag, start, stop)), 'w') as log:
    r = subprocess.run(['sarvey', '-f', cfg, start, stop], cwd=d, stdout=log, stderr=subprocess.STDOUT)
print(tag, 'steps', start, stop, 'exit', r.returncode, 'sec', round(time.time() - t))
