import os,bz2,zlib,subprocess,statistics,glob,csv,sys
W="/home/builder/own"; P="/home/builder/bench"
os.makedirs(W+"/data",exist_ok=True); os.makedirs(W+"/streams",exist_ok=True)
# arabic wikipedia chunks from the first 30MB of the dump (wikitext, not cleaned)
d=bz2.BZ2Decompressor(); raw=open(W+"/arwiki-head.bz2","rb").read(); out=b""
while raw and len(out)<14_000_000:
    try: out+=d.decompress(raw); raw=d.unused_data; d=bz2.BZ2Decompressor()
    except EOFError: break
    except Exception as e: break
txt=out.decode("utf-8","ignore"); start=len(txt)//4
for i in range(4):
    chunk=txt[start+i*1_500_000:start+(i+1)*1_500_000]
    open(f"{W}/data/arabic_wikipedia_{i}.txt","w",encoding="utf-8").write(chunk)
for f in glob.glob(W+"/own2/*"): 
    os.system(f"cp {f} {W}/data/")
files=sorted(glob.glob(W+"/data/*"))
DEC=["rattle-faster","libdeflate-clang","libdeflate-gcc","isa-l-clang","zlib-ng-clang","zlib-rs","zlib-clang"]
N=15
def drv(prog,task,level,pairs):
    cmd=["taskset","-c","2",f"{P}/programs/{prog}",task,str(level)]
    for s,f in pairs: cmd+= [str(s),f]
    r=subprocess.run(cmd,cwd=P,capture_output=True,env={"MIMALLOC_PURGE_DELAY":"-1"})
    assert r.returncode==0,(prog,task,r.stderr[:200])
    t,l=r.stderr.decode().strip().split("\n")[-1].split()
    return int(t),int(l),r.stdout
rows=[]
for f in files:
    orig=open(f,"rb").read(); n=len(orig)
    sp=f"{W}/streams/{os.path.basename(f)}.z"; z=zlib.compress(orig,6); open(sp,"wb").write(z)
    for d_ in DEC:
        ts=[]
        for _ in range(N):
            t,l,o=drv(d_,"decompress-zlib",0,[(n,sp)]); assert o[:l]==orig,(d_,f); ts.append(t)
        rows.append(("decompress",d_,os.path.basename(f),n,len(z),statistics.median(ts),min(ts)))
        print(rows[-1],flush=True)
    for lvl in (1,6):
        for c in ("rattle-faster","libdeflate-clang"):
            ts=[]
            for _ in range(7):
                t,l,o=drv(c,"compress-zlib",lvl,[(n,f)]); assert zlib.decompress(o[:l])==orig; ts.append(t)
            rows.append((f"compress-L{lvl}",c,os.path.basename(f),n,l,statistics.median(ts),min(ts)))
            print(rows[-1],flush=True)
with open(W+"/e2.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["task","codec","file","bytes","coded_bytes","median_ns","min_ns"]); w.writerows(rows)
print("E2DONE",flush=True)
