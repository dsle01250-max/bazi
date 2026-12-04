"""Real isolated Git/Node/Python gateway publication and lifecycle integration test."""
import json, pathlib, tempfile, subprocess, shutil, sys, os, hashlib
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
checks=[]
env={**os.environ,"RESEARCH_PYTHON":sys.executable,"PYTHONDONTWRITEBYTECODE":"1"}
def check(name,condition):
    assert condition,name
    checks.append(name)
    print("LEGACY_PUBLICATION_PASS "+name,flush=True)
def run(cwd,*args,code=0):
    r=subprocess.run(args,cwd=cwd,env=env,capture_output=True,text=True,encoding="utf-8")
    assert r.returncode==code,(args,r.returncode,r.stderr,r.stdout)
    return r
def write(path,val):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(val,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory() as t:
    repo=pathlib.Path(t)/"repo";repo.mkdir()
    assets=repo/"工具/研究资产_chatgpt";assets.mkdir(parents=True)
    # Copy the actual static local module closure of cli.mjs, rather than a stale
    # hardcoded list of module filenames. Node import resolution remains the final check.
    import re
    local_imports=re.compile(r"""(?m)^\s*(?:import\s+(?:[^;\n]*?\s+from\s+)?|export\s+[^;\n]*?\s+from\s+)["'](\.[^"']+)["']""")
    copied=set()
    def copy_module(src):
        src=src.resolve()
        assert src.is_relative_to(HERE) and src.is_file(),("unavailable/outside local module",str(src))
        if src in copied: return
        copied.add(src)
        dest=assets/src.relative_to(HERE);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
        if src.suffix in (".mjs",".js"):
            for spec in local_imports.findall(src.read_text(encoding="utf-8")):
                copy_module(src.parent/spec)
    copy_module(HERE/"cli.mjs")
    check("real static local module closure copied",all((assets/p.relative_to(HERE)).read_bytes()==p.read_bytes() for p in copied) and len(copied)>1)
    for n in ("registry.json","external_registry.json","legacy_bridge.py"):
        shutil.copy2(HERE/n,assets/n)
    original="工具/传承引擎/jiuzhi_九执历.py";(repo/original).parent.mkdir(parents=True);shutil.copy2(ROOT/original,repo/original)
    for n in ("cache_seed.json","cache_m02.json","cache_m02_variants.json","lifecycle_events.json"):write(assets/n,[])
    write(assets/"migration_status.json",{"mode":"RESEARCH_ALLOWED"})
    evidence=repo/"fixture.txt";evidence.write_text("GATE_FIXTURE_ALPHA GATE_FIXTURE_BETA\n",encoding="utf-8")
    cli=lambda *a,code=0:run(repo,"node",str(assets/"cli.mjs"),*a,code=code)
    bridge=lambda *a,code=0:run(repo,sys.executable,str(assets/"legacy_bridge.py"),*a,code=code)
    write(assets/"lifecycle_index.json",json.loads(cli("lifecycle-index").stdout))
    run(repo,"git","init","-q");run(repo,"git","config","user.name","fixture");run(repo,"git","config","user.email","fixture@example.invalid");run(repo,"git","add",".");run(repo,"git","commit","-qm","fixture")
    operator="external.jiuzhi.jya.v01";inputfile=pathlib.Path(t)/"input.json";write(inputfile,[0])
    request={"operator":operator,"preset":"legacy","params":{},"input":[0]}
    reason="isolated existing endpoint regression fixture only"
    plan={"request":request,"keywords":["GATE_FIXTURE_ALPHA","GATE_FIXTURE_BETA"],"delta":reason,"scope":"isolated synthetic engineering regression","reused":[],"disposition":"REGRESSION"}
    planfile=pathlib.Path(t)/"plan.json";write(planfile,plan)
    receipt=json.loads(cli("prepare",str(planfile)).stdout)
    check("real prepared paths",all(x["paths"]==["fixture.txt"] for x in receipt["matches"]))
    receipt["reviews"]={"fixture.txt":{"disposition":"RELATED","reason":"synthetic fixture"}}
    receiptfile=repo/"preflight.json";write(receiptfile,receipt)
    args=("run",operator,"--input",str(inputfile),"--allow-new","--reason",reason,"--publish","--preflight",str(receiptfile))
    evidence.write_text("uncommitted modification\n",encoding="utf-8")
    check("tracked source changes blocked","tracked working tree differs" in bridge(*args,code=2).stderr)
    run(repo,"git","restore","fixture.txt")
    value=json.loads(bridge(*args).stdout)
    check("actual authorized legacy publish",value["status"]=="NEW" and value["value"]==0 and value["receipt"]["preflightHash"]==sha(receiptfile))
    key=value["key"];resultpath=assets/"runs_legacy"/(key+".json")
    check("actual cache-only legacy reuse",json.loads(bridge("plan",operator,"--input",str(inputfile)).stdout)["status"]=="REUSE")
    pending=json.loads(cli("lifecycle-audit",code=2).stdout)
    check("orphan legacy result detected",pending["pending"]==[key])
    check("next computation blocked by pending", "unpublished lifecycle results" in cli("authorize-external",str(receiptfile),json.dumps(request),reason,code=2).stderr)
    artifacts=[{"path":"fixture.txt","role":r,"rev":None,"sha256":sha(evidence)} for r in ("evidence","experiment","report","status","handoff")]
    artifacts.append({"path":"preflight.json","role":"preflight","rev":None,"sha256":sha(receiptfile)})
    ev={"id":"fixture.legacy@1","claimId":"fixture.legacy","version":1,"prev":None,"action":"SUPPORT","status":"SUPPORTED","origin":"NEW_RUN","round":"fixture","statement":"gateway fixture only","scope":"not historical evidence","discriminator":"existing endpoint","reason":reason,"levels":["NONE"],"dependsOn":[],"results":[{"key":key,"resultHash":value["resultHash"]}],"artifacts":artifacts}
    write(assets/"lifecycle_events.json",[ev]);write(assets/"lifecycle_index.json",json.loads(cli("lifecycle-index").stdout))
    check("legacy result registered and pending cleared",json.loads(cli("lifecycle-audit").stdout)["pending"]==[])
    original_record=resultpath.read_text(encoding="utf-8");v=json.loads(original_record);v["receipt"]["preflightHash"]="0"*64;write(resultpath,v)
    check("wrong preflight hash blocked","legacy result/receipt mismatch" in cli("lifecycle-audit",code=2).stderr)
    resultpath.write_text(original_record,encoding="utf-8");resultpath.unlink()
    check("missing indexed legacy result blocked","missing indexed result" in cli("lifecycle-audit",code=2).stderr)
    resultpath.write_text(original_record,encoding="utf-8");v=json.loads(original_record);v["value"]=9;write(resultpath,v)
    check("changed legacy value blocked","legacy cache integrity" in cli("lifecycle-audit",code=2).stderr)
    resultpath.write_text(original_record,encoding="utf-8")
    run(repo,"git","add",".");run(repo,"git","commit","-qm","published fixture")
    check("committed publication audits",json.loads(cli("lifecycle-audit","HEAD^").stdout)["pending"]==[])
report={"schema":1,"passed":len(checks),"failed":0,"checks":checks,"scope":"actual isolated Git+Node+Python, original jya endpoint fixture; no real research publication"}
write(out/"legacy-publication-selftest.json",report)
print("LEGACY_PUBLICATION_SUMMARY "+json.dumps(report,ensure_ascii=False),flush=True)
