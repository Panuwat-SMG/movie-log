#!/usr/bin/env python3
"""Diff a stored img against its .b64 file and print [[old_str,new_str],...] for db_str_replace.
Usage: python3 scripts/b64fix.py <db_query as_file output> <doc-id> <file.b64>"""
import json,sys,difflib
qfile,docid,b64=sys.argv[1:4]
for l in open(qfile):
    if '{' in l:
        d=json.loads(l[l.index('{'):])
        if d['id']==docid: got=d['data']['img']
want='data:image/jpeg;base64,'+open(b64).read().strip()
sm=difflib.SequenceMatcher(None,got,want,autojunk=False)
ops=[o for o in sm.get_opcodes() if o[0]!='equal']
# merge ops closer than 12 chars
merged=[]
for o in ops:
    if merged and o[1]-merged[-1][2]<12:
        m=merged[-1]; merged[-1]=('replace',m[1],o[2],m[3],o[4])
    else: merged.append(o)
out=[]
for _,i1,i2,j1,j2 in merged:
    for pad in range(4,60):
        a,b=max(0,i1-pad),min(len(got),i2+pad)
        old=got[a:b]
        if got.count(old)==1:
            new=got[a:i1]+want[j1:j2]+got[i2:b]; out.append((old,new)); break
print(json.dumps(out))
