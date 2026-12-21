def span_replace(p, old, new):
    runs=p.runs; text="".join(r.text for r in runs)
    s=text.find(old); assert s>=0, ("NOT FOUND", old[:60]); e=s+len(old)
    pos=0; first=True
    for r in runs:
        a,b=pos,pos+len(r.text); pos=b
        if b<=s or a>=e: continue
        t=r.text; ls=max(s,a)-a; le=min(e,b)-a
        if first: r.text=t[:ls]+new+t[le:]; first=False
        else: r.text=t[:ls]+t[le:]
    return True
