#!/usr/bin/env python3
"""Fails if any page would render blank: window.__PAGE__ must match a <section data-page>."""
import re,glob,sys
bad=[]
for f in sorted(glob.glob('**/index.html',recursive=True)):
    t=open(f,encoding='utf-8').read()
    if 'http-equiv="refresh"' in t: continue
    m=re.search(r'window\.__PAGE__\s*=\s*"([^"]+)"',t)
    if not m: continue
    pid=m.group(1); secs=re.findall(r'data-page="([^"]+)"',t)
    if pid not in secs: bad.append(f'{f}: __PAGE__="{pid}" but sections are {secs[:6]}')
if bad: print('BLANK PAGE RISK:\n'+'\n'.join(bad)); sys.exit(1)
print('All pages OK')
