#!/usr/bin/env python3
"""Create sarvey/config_<tag>.json from a base config with section.key=value overrides and run the given steps."""
import os, re, subprocess, sys, time
proj, base_tag, tag, start, stop = sys.argv[1:6]
d = os.path.join(proj, 'sarvey')
c = open(os.path.join(d, 'config_%s.json' % base_tag)).read()
for ov in ['general.output_path="outputs_%s/"' % tag] + sys.argv[6:]:
    key, val = ov.split('=', 1); section, key = key.split('.')
    i = c.index(section + ': {'); j = c.index('},', i)
    new, n = re.subn(r'(\b%s: )[^,\n]*' % key, lambda m: m.group(1) + val, c[i:j], count=1)
    assert n == 1, ov
    c = c[:i] + new + c[j:]
cfg = 'config_%s.json' % tag
open(os.path.join(d, cfg), 'w').write(c)
t = time.time()
with open(os.path.join(d, 'sarvey_run_%s_%s_%s.log' % (tag, start, stop)), 'w') as log:
    r = subprocess.run(['sarvey', '-f', cfg, start, stop], cwd=d, stdout=log, stderr=subprocess.STDOUT)
print(tag, 'steps', start, stop, 'exit', r.returncode, 'sec', round(time.time() - t))
