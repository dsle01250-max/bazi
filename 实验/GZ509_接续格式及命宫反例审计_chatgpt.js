// GZ509 actual V8 test body. Python parser checks translated to JS for fixture only.
const mod=x=>(x%12+12)%12;
let s={n:0,oldNew:0,newManual:0,oldManual:0,reflect:0,shift:0};
for(let n=1;n<=12;n++)for(let h=0;h<12;h++){
 const b=mod(1-n),a=Array.from({length:12},(_,i)=>[mod(b+i),mod(h+i)]).find(x=>x[1]===3)[0],old=mod(n+h+2),now=mod(4-n-h),shen=mod(n+1+h);
 s.n++;s.oldNew+=old===now;s.newManual+=now===a;s.oldManual+=old===a;s.reflect+=now===mod(5-shen);s.shift+=now===mod(shen+1);
}
if(JSON.stringify(s)!==JSON.stringify({n:144,oldNew:24,newManual:144,oldManual:24,reflect:144,shift:24}))throw Error("formula");
const PREFIX=/^(?:(?:研究整理|原始证据|凭证|实验)\/|备忘\/增量备忘_\d{8}_)GZ(\d+)(?=[_转])/;
const STATE=/^研究整理\/(GZ\d+)_状态(?:与)?日志增量_chatgpt\.md$/;
const NEXT=/^凭证\/(GZ\d+)转(GZ\d+)_.+_chatgpt\.md$/;
function check(f){
 let ks=Object.keys(f),ss=ks.filter(p=>STATE.test(p));
 if(!ss.length)return "NO_STATE";
 let completed=Math.max(...ss.map(p=>+p.match(STATE)[1].slice(2))),latest=Math.max(...ks.filter(p=>PREFIX.test(p)).map(p=>+p.match(PREFIX)[1]));
 if(latest>completed)return "NEWER_INCOMPLETE";
 let st=ss.filter(p=>+p.match(STATE)[1].slice(2)===completed);if(st.length!==1)return "DUPLICATE_STATE";
 if(!new RegExp("^# GZ"+completed+"(?:\\s|$)","m").test(f[st[0]]))return "WRONG_HEADER";
 let rs=ks.filter(p=>NEXT.test(p)&&+p.match(NEXT)[1].slice(2)===completed);if(rs.length!==1)return "RECEIPT_COUNT";
 let receipt=rs[0],nn=+receipt.match(NEXT)[2].slice(2),explicit=[...new Set([...f[st[0]].matchAll(/(?:接续凭证\/|凭证\/)(GZ\d+转GZ\d+_[^\s。；]+?_chatgpt\.md)/g)].map(x=>x[1]))];
 if(nn!==completed+1||(explicit.length&&(explicit.length!==1||explicit[0]!==receipt.split("/")[1])))return "RECEIPT_MISMATCH";
 let ev=ks.filter(p=>p.startsWith("原始证据/GZ"+completed+"_")&&/_(chatgpt|codex)\.md$/.test(p)),an=ks.filter(p=>p!==st[0]&&(p.startsWith("研究整理/GZ"+completed+"_")&&p.endsWith("_chatgpt.md")||new RegExp("^备忘/增量备忘_\\d{8}_GZ"+completed+"_.+_chatgpt\\.md$").test(p))),ex=ks.filter(p=>p.startsWith("实验/GZ"+completed+"_"));
 if(!ev.length||!an.length)return "MISSING_EVIDENCE_ANALYSIS";
 if([receipt,...ev,...an,...ex].some(p=>!f[p].trim()))return "EMPTY";
 return "GZ"+completed+"->GZ"+nn;
}
const st="研究整理/GZ509_状态与日志增量_chatgpt.md",receipt="凭证/GZ509转GZ510_项目统一入口与仪天前置补齐_chatgpt.md",ev="原始证据/GZ509_项目文档审计与命宫勘误_chatgpt.md",an="研究整理/GZ509_项目记忆与验收缺口审计_chatgpt.md",ex="实验/GZ509_接续格式及命宫反例审计_chatgpt.js";
const old={"研究整理/GZ508_全体系细拆及前置依赖缺口审计_chatgpt.md":"body","备忘/GZ508_状态与日志增量_原子化前置审计_chatgpt.md":"[ChatGPT-Web GZ508]","凭证/GZ508转GZ509_前置优先与仪天诸变定度_chatgpt.md":"body"};
const good={...old,[st]:"# GZ509 状态与日志增量\n接续："+receipt+"\n",[receipt]:"body",[ev]:"body",[an]:"body",[ex]:"body"};
const results={old:check(old),good:check(good),badTitle:check({...good,[st]:"[ChatGPT-Web GZ509]"}),duplicate:check({...good,"凭证/GZ509转GZ510_额外_chatgpt.md":"body"}),empty:check({...good,[ev]:""}),newer:check({...good,"研究整理/GZ510_草稿_chatgpt.md":"body"})};
if(JSON.stringify(results)!==JSON.stringify({old:"NO_STATE",good:"GZ509->GZ510",badTitle:"WRONG_HEADER",duplicate:"RECEIPT_COUNT",empty:"EMPTY",newer:"NEWER_INCOMPLETE"}))throw Error(JSON.stringify(results));
console.log({formula:s,fixture:results});
