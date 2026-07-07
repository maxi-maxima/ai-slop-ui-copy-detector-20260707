#!/usr/bin/env python
import argparse,re,sys
PHRASES=['seamless experience','unlock your potential','revolutionize','cutting-edge','effortlessly','supercharge','game changer','all-in-one platform','intuitive interface']
def scan(text):
    out=[]
    for i,line in enumerate(text.splitlines(),1):
        low=line.lower()
        hits=[p for p in PHRASES if p in low]
        if hits:
            suggestion=line
            for h in hits: suggestion=re.sub(re.escape(h),'[specific user outcome]',suggestion,flags=re.I)
            out.append((i,hits,suggestion.strip()))
    return out
def main(argv=None):
    ap=argparse.ArgumentParser(description='Detect generic AI-slop phrases in UI and landing-page copy.')
    ap.add_argument('file'); ap.add_argument('--max-findings',type=int,default=0)
    ns=ap.parse_args(argv); rows=scan(open(ns.file,encoding='utf-8').read())
    for i,h,s in rows: print(f'line {i}: {", ".join(h)} -> {s}')
    print(f'summary: {len(rows)} generic-copy findings')
    return 1 if ns.max_findings and len(rows)>ns.max_findings else 0
if __name__=='__main__': sys.exit(main())
