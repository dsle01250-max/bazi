"""Engineering smoke tests of all pinned original Python entrypoints, no production runs."""
import importlib.util, pathlib, tempfile, subprocess, sys, json, os, math
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
spec=importlib.util.spec_from_file_location("legacy_bridge",HERE/"legacy_bridge.py")
bridge=importlib.util.module_from_spec(spec);spec.loader.exec_module(bridge)
common=[1990,6,15,12,0,39.9,116.4,8] # existing original engine demo, not personal data
casefile=ROOT/"工具/qualitative_state_engine_codex/cases.json"
case=json.loads(casefile.read_text(encoding="utf-8"))["cases"][0]
samples={
"external.qizheng.chart.v022":common,
"external.frame.ascendant.v01":common,
"external.frame.houses.v01":[5],
"external.bazi.chart.v01":common,
"external.ziwei.chart.v01":common,
"external.ziwei.bureau.v01":[0,2],
"external.ziwei.anchor.v01":[1,2],
"external.vedic.chart.v01":common,
"external.western.chart.v01":common,
"external.jiuzhi.jya.v01":[90],
"external.jiuzhi.rahu.v01":[[2451545,125],2451545],
"external.bazi.semantics.v01":[["庚午","壬午","辛亥","甲午"]],
"external.bazi.qualitative.v01":[case]}
assert set(samples)==set(bridge.REGISTRY["operators"])
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
rows=[]
with tempfile.TemporaryDirectory() as tmp:
    tmp=pathlib.Path(tmp)
    for id,args in samples.items():
        row={"id":id,"scope":"original engine runtime smoke only"}
        try:
            s=bridge.REGISTRY["operators"][id]
            sig=bridge.signature(id,s,args)
            assert "MISSING" not in sig["environment"]["packages"].values()
            # A fresh process per operator prevents Python module-name contamination.
            data=tmp/"input.json";data.write_text(json.dumps(args,ensure_ascii=False),encoding="utf-8")
            worker="import sys,json;sys.path.insert(0,sys.argv[1]);import legacy_bridge as b; a=json.load(open(sys.argv[3],encoding='utf-8'));s=b.REGISTRY['operators'][sys.argv[2]];v=b.execute(s,a);print(json.dumps(v,ensure_ascii=False,allow_nan=False))"
            p=subprocess.run([sys.executable,"-c",worker,str(HERE),id,str(data)],capture_output=True,text=True,encoding="utf-8",timeout=60)
            assert p.returncode==0,p.stderr
            v=json.loads(p.stdout)
            if id in ["external.qizheng.chart.v022","external.bazi.chart.v01","external.ziwei.chart.v01","external.vedic.chart.v01","external.western.chart.v01"]: assert isinstance(v,str) and len(v)>100
            elif id=="external.frame.ascendant.v01": assert len(v)==2 and 0<=v[0]<360 and 0<=v[1]<12
            elif id=="external.frame.houses.v01": assert len(v)==12 and len({x["星座序"] for x in v})==12
            elif id=="external.ziwei.bureau.v01": assert 2<=v[0]<=6
            elif id=="external.ziwei.anchor.v01": assert v==1
            elif id=="external.jiuzhi.jya.v01": assert abs(v-3438)<1e-9
            elif id=="external.jiuzhi.rahu.v01": assert abs(v-125)<1e-9
            else: assert isinstance(v,dict) and len(v)>0
            record={"key":bridge.digest(sig),"signature":sig,"value":v,"resultHash":bridge.digest(v)}
            bridge.validate_record(record,sig)
            # Real gateway CLI must block new unreviewed computation; no writes allowed.
            p=subprocess.run([sys.executable,str(HERE/"legacy_bridge.py"),"plan",id,"--input",str(data)],capture_output=True,text=True,encoding="utf-8")
            assert p.returncode==2 and json.loads(p.stdout)["status"]=="BLOCKED_CACHE_MISS",(p.returncode,p.stdout,p.stderr)
            p=subprocess.run([sys.executable,str(HERE/"legacy_bridge.py"),"run",id,"--input",str(data),"--allow-new","--reason","engineering negative control","--publish"],capture_output=True,text=True,encoding="utf-8")
            assert p.returncode==2 and "preflight" in p.stderr,(p.returncode,p.stdout,p.stderr)
            row.update(status="PASS",record=record,cacheMissBlocked=True,unreviewedBlocked=True)
        except Exception as e:
            row.update(status="FAIL",error=repr(e))
        rows.append(row)
        print("LEGACY_SMOKE "+json.dumps({k:v for k,v in row.items() if k!="record"},ensure_ascii=False),flush=True)
report={"schema":1,"scope":"13 original entrypoints, original demo/structural fixtures; not historical model validation, no production result publication","python":sys.version,"packages":{n:bridge.importlib.metadata.version(n) for n in ["ephem","lunardate"]},"rows":rows,"passed":sum(r["status"]=="PASS" for r in rows),"failed":sum(r["status"]=="FAIL" for r in rows)}
(out/"legacy-runtime-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("LEGACY_SUMMARY "+json.dumps({k:v for k,v in report.items() if k!="rows"},ensure_ascii=False),flush=True)
print("LEGACY_REPORT_META "+json.dumps({"sha256":bridge.hashlib.sha256((out/"legacy-runtime-report.json").read_bytes()).hexdigest(),"size":(out/"legacy-runtime-report.json").stat().st_size}),flush=True)
raw=(out/"legacy-runtime-report.json").read_text(encoding="utf-8")
for i in range(0,len(raw),8000): print("LEGACY_REPORT_CHUNK "+json.dumps({"i":i//8000,"text":raw[i:i+8000]},ensure_ascii=False),flush=True)
sys.exit(bool(report["failed"]))
