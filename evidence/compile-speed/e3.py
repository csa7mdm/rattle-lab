import os,subprocess,time,statistics,csv,glob,sys
R="/home/builder/rattle/rattle"; O="/home/builder/e3"; os.makedirs(O,exist_ok=True)
env=dict(os.environ); env["PATH"]="/home/builder/.cargo/bin:"+env["PATH"]
LIBS="core,os,access,heap,global,alloc,std".split(",")
libargs=[f"{c}={R}/bazel-bin/library/{c}/{c}.rti" for c in LIBS]
def t(cmd,**k):
    s=time.perf_counter_ns(); r=subprocess.run(cmd,capture_output=True,env=env,**k); return (time.perf_counter_ns()-s)/1e6,r
progs=sorted(os.path.basename(os.path.dirname(os.path.dirname(p))) for p in glob.glob(R+"/tests/first_programs/*/src/main.rt"))
N=int(sys.argv[1]) if len(sys.argv)>1 else 10
rows=[]
for p in progs:
    src=f"{R}/tests/first_programs/{p}/src/main.rt"
    rs=f"{O}/{p}.rs"; open(rs,"w").write("".join(l for l in open(src) if not l.startswith("#![dialect")))
    lines=sum(1 for _ in open(src))
    rat=lambda: t([R+"/build/rattle","build","--unproved","--crate-name",p,"--output",f"{O}/{p}.rat","--library-crates",",".join(LIBS),*libargs,f"{p}={src},core,std"],cwd=R)
    rd=lambda extra=[]: t(["rustc","--edition","2021","-C","opt-level=0",*extra,"-o",f"{O}/{p}.rust",rs])
    for name,fn in (("rattle-unproved",rat),("rustc-debug",rd),("rustc-debug-nodebuginfo",lambda: rd(["-C","debuginfo=0"]))):
        fn() # warmup
        ts=[]
        for _ in range(N):
            ms,r=fn(); assert r.returncode==0,(name,p,r.stderr[:300]); ts.append(ms)
        rows.append((p,lines,name,statistics.median(ts),min(ts),max(ts)))
        print(rows[-1],flush=True)
    # sanity: same stdout from both binaries
    a=subprocess.run([f"{O}/{p}.rat"],capture_output=True,input=b"",timeout=20).stdout; b=subprocess.run([f"{O}/{p}.rust"],capture_output=True,input=b"",timeout=20).stdout
    rows.append((p,lines,"same-stdout",int(a==b),0,0)); print(rows[-1],flush=True)
with open(O+"/e3.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["program","lines","tool","median_ms","min_ms","max_ms"]); w.writerows(rows)
print("E3DONE",flush=True)
