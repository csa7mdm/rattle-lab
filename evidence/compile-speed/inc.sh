cat > /tmp/inc.py <<'EOT'
import subprocess,time,os,select,statistics,csv,re
R="/home/builder/rattle/rattle"; O="/home/builder/e3"; LIBS="core,os,access,heap,global,alloc,std".split(",")
libargs=[f"{c}={R}/bazel-bin/library/{c}/{c}.rti" for c in LIBS]
env=dict(os.environ); env["PATH"]="/home/builder/.cargo/bin:"+env["PATH"]
rows=[]
for prog in ("todo","search_tree","bank"):
    src=f"{R}/tests/first_programs/{prog}/src/main.rt"; base=open(src).read()
    m=re.search(r'println!\("',base); assert m
    def edit(i): return base[:m.end()]+f"e{i} "+base[m.end():]
    # rattle incremental
    w=f"{O}/{prog}_inc.rt"; open(w,"w").write(base)
    p=subprocess.Popen([R+"/build/rattle","build","--unproved","--incremental","--crate-name",prog,"--output",f"{O}/{prog}_inc","--library-crates",",".join(LIBS),*libargs,f"{prog}={w},core,std"],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    def wait_ok():
        buf=b""
        while not buf.endswith(b"ok\n"):
            c=os.read(p.stdout.fileno(),4096); assert c,"eof"; buf+=c
        return buf
    wait_ok(); ts=[]
    for i in range(1,31):
        open(w,"w").write(edit(i)); s=time.perf_counter_ns(); p.stdin.write(b"\n"); p.stdin.flush(); wait_ok(); ts.append((time.perf_counter_ns()-s)/1e6)
    p.kill(); out=subprocess.run([f"{O}/{prog}_inc"],capture_output=True,input=b"").stdout
    assert b"e30 " in out, "edit not reflected in binary"
    rows.append((prog,"rattle-incremental-enter-to-ok",statistics.median(ts),min(ts),max(ts)))
    # rustc incremental
    rs=f"{O}/{prog}_inc.rs"; idir=f"{O}/incr_{prog}"; os.system(f"rm -rf {idir}")
    def rb(i):
        open(rs,"w").write("".join(l for l in edit(i).splitlines(True) if not l.startswith("#![dialect")))
        s=time.perf_counter_ns(); r=subprocess.run(["rustc","--edition","2021","-C","opt-level=0","-C",f"incremental={idir}","-o",f"{O}/{prog}_inc.rust",rs],capture_output=True,env=env); assert r.returncode==0,r.stderr[:200]; return (time.perf_counter_ns()-s)/1e6
    rb(0); ts=[rb(i) for i in range(1,31)]
    rows.append((prog,"rustc-incremental",statistics.median(ts),min(ts),max(ts)))
    for r in rows[-2:]: print(r,flush=True)
with open(O+"/e3_incremental.csv","w",newline="") as f:
    w2=csv.writer(f); w2.writerow(["program","tool","median_ms","min_ms","max_ms"]); w2.writerows(rows)
print("INCDONE")
EOT
sudo -u builder python3 /tmp/inc.py
cp /home/builder/e3/e3_incremental.csv /tmp/; chmod a+r /tmp/e3_incremental.csv