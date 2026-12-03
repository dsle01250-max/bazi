"""Content-addressed gateway to existing pinned Python engines; no duplicate implementations."""
import argparse, hashlib, importlib.util, importlib.metadata, json, pathlib, sys, os, subprocess
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
REGISTRY=json.loads((HERE/"external_registry.json").read_text(encoding="utf-8"))
def canon(x): return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",",":"), allow_nan=False)
def digest(x): return hashlib.sha256(canon(x).encode("utf-8")).hexdigest()
def git_blob(data): return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def verify_source(source):
    file=ROOT/source["path"]
    data=file.read_bytes()
    if git_blob(data)!=source["gitBlob"] and git_blob(data.replace(b"\r\n",b"\n"))!=source["gitBlob"]:
        raise ValueError("BLOCKED pinned engine source changed: "+source["path"])
def env(spec):
    packages={}
    for name in spec["packages"]:
        try: packages[name]=importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError: packages[name]="MISSING"
    return {"python":sys.version,"packages":packages}
def signature(id,spec,args):
    for source in spec["sources"]: verify_source(source)
    return {"id":id,"source":spec["sources"],"contract":spec["contract"],"adapter":spec.get("adapter"),"input":args,"environment":env(spec),"bridgeSHA256":hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()}
def execute(spec,args):
    file=ROOT/spec["path"]
    sys.path.insert(0,str(file.parent))
    module_name="_registered_legacy_engine"
    module_spec=importlib.util.spec_from_file_location(module_name,file)
    module=importlib.util.module_from_spec(module_spec)
    sys.modules[module_name]=module
    module_spec.loader.exec_module(module)
    if spec.get("adapter")=="parse_pillars": return module.analyze(module.parse_pillars(args[0]))
    if spec.get("adapter")=="QualitativeStateEngine": return module.QualitativeStateEngine().evaluate(args[0])
    return getattr(module,spec["function"])(*args)
def validate_record(r, expected=None):
    if not isinstance(r,dict) or r.get("key")!=digest(r["signature"]) or r.get("resultHash")!=digest(r["value"]):
        raise ValueError("BLOCKED legacy cache integrity")
    if expected is not None and canon(r["signature"])!=canon(expected):
        raise ValueError("BLOCKED legacy signature mismatch")
    return r
def audit_results():
    records=[]
    directory=HERE/"runs_legacy"
    if directory.exists():
        for p in sorted(directory.glob("*.json")):
            r=validate_record(json.loads(p.read_text(encoding="utf-8")))
            if p.stem!=r["key"]: raise ValueError("BLOCKED legacy filename/key mismatch")
            records.append({"key":r["key"],"resultHash":r["resultHash"],"receipt":r.get("receipt"),"id":r["signature"]["id"]})
    return records
def authorize_external(id,args,preflight,reason):
    if not preflight: raise ValueError("BLOCKED --preflight <reviewed receipt> required")
    request={"operator":id,"preset":"legacy","params":{},"input":args}
    r=subprocess.run(["node",str(HERE/"cli.mjs"),"authorize-external",str(preflight),json.dumps(request,ensure_ascii=False),reason],capture_output=True,text=True,encoding="utf-8")
    if r.returncode: raise ValueError("BLOCKED legacy unified gate: "+r.stderr.strip())
    return json.loads(r.stdout)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command",choices=["list","plan","run","audit-results"])
    ap.add_argument("id",nargs="?")
    ap.add_argument("--input",type=pathlib.Path,help="JSON positional arguments array, explicitly supplied")
    ap.add_argument("--allow-new",action="store_true")
    ap.add_argument("--reason")
    ap.add_argument("--publish",action="store_true")
    ap.add_argument("--preflight",type=pathlib.Path)
    a=ap.parse_args()
    if a.command=="audit-results": print(json.dumps(audit_results(),ensure_ascii=False));return 0
    if a.command=="list": print(json.dumps(REGISTRY,ensure_ascii=False,indent=2));return 0
    spec=REGISTRY["operators"].get(a.id)
    if spec is None or a.input is None: raise ValueError("BLOCKED registered id and input file required")
    args=json.loads(a.input.read_text(encoding="utf-8"))
    if not isinstance(args,list) or not spec["arity"][0]<=len(args)<=spec["arity"][1]: raise ValueError("BLOCKED invalid positional input")
    sig=signature(a.id,spec,args);key=digest(sig)
    paths=[HERE/"runs_legacy"/(key+".json")]
    records=[]
    for path in paths:
        if path.exists():
            r=json.loads(path.read_text(encoding="utf-8"))
            validate_record(r,sig)
            if r["key"]!=key: raise ValueError("BLOCKED legacy cache key")
            records.append(r)
    if len(records)>1 and records[0]["resultHash"]!=records[1]["resultHash"]: raise ValueError("BLOCKED conflicting cache records")
    if records:
        print(json.dumps({"status":"REUSE",**records[0]},ensure_ascii=False,indent=2));return 0
    if a.command=="plan":
        print(json.dumps({"status":"BLOCKED_CACHE_MISS","key":key,"signature":sig},ensure_ascii=False,indent=2));return 2
    if not a.allow_new or not (a.reason or "").strip(): raise ValueError("BLOCKED cache miss; explicit --allow-new and --reason required")
    if "MISSING" in sig["environment"]["packages"].values(): raise ValueError("BLOCKED missing original engine package")
    if not a.publish: raise ValueError("BLOCKED legacy new execution requires --publish")
    auth=authorize_external(a.id,args,a.preflight,a.reason)
    value=execute(spec,args);record={"key":key,"signature":sig,"value":value,"resultHash":digest(value),"reason":a.reason,"receipt":{"preflightHash":auth["preflightHash"],"preflightHead":auth["preflightHead"],"runtime":sys.version}}
    path=paths[0];path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("x",encoding="utf-8",newline="\n") as out: json.dump(record,out,ensure_ascii=False,allow_nan=False);out.write("\n")
    print(json.dumps({"status":"NEW",**record},ensure_ascii=False,indent=2));return 0
if __name__=="__main__":
    try: sys.exit(main())
    except (ValueError,KeyError,TypeError,OSError,ImportError) as exc: print(str(exc),file=sys.stderr);sys.exit(2)
