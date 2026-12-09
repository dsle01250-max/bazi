// GZ1027 conditional name-number comparison, frozen GZ1025/GZ528/GZ821
function experiment(input){
const native=[{h:"奎",first:1,last:17,cut:3,pre:"惊蛰",post:"春分"},{h:"柳",first:1,last:14,cut:10,pre:"小暑",post:"大暑"}];
const rows=native.flatMap(n=>{const x=input.find(r=>r.h===n.h);return Array.from({length:n.last},(_,i)=>{const d=i+1,truth=d<n.cut?x.earlier:x.later;return {h:n.h,d,term:d<n.cut?n.pre:n.post,truth,foot:x.earlier,geo:x.later,han:d<=x.hanWidth?(d<x.hanBoundary?x.earlier:x.later):null,song:d<x.songWidth?(d<x.songBoundary?x.earlier:x.later):null,yuan:d<x.yuanWidth?(d<x.yuanBoundary?x.earlier:x.later):null};});});
const domains=["foot","geo","han","song","yuan"];
function metrics(r){return Object.fromEntries(domains.map(k=>{const valid=r.filter(x=>x[k]!==null);return [k,{n:valid.length,hit:valid.filter(x=>x[k]===x.truth).length,diff:valid.filter(x=>x[k]!==x.truth).map(x=>x.h+x.d),excluded:r.filter(x=>x[k]===null).map(x=>x.h+x.d)}];}));}
const common=rows.filter(r=>domains.every(k=>r[k]!==null));
const anchors=input.map(x=>({h:x.h,qrBoundary:native.find(n=>n.h===x.h).cut,han:x.hanBoundary,song:x.songBoundary,yuan:x.yuanBoundary,numberShiftHanSong:x.songBoundary-x.hanBoundary,numberShiftSongYuan:x.yuanBoundary-x.songBoundary}));
const timing={yearSpan:999-724,sourceRate:83,conditionalShift:(999-724)/83,modernApproxFromKotykChineseDegrees:3.89,scope:"724 baseline attributed by transmitted table; 999 note has ambiguous 月/日 and correction direction based on Kotyk. 275/83 only tests size against textual >3; does not reconstruct an observed solar longitude."};
const checks=[],ok=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
ok("31 actual ordinal positions from two table sections",rows.length===31);
ok("both host labels span two term-associated palace roles",native.every(n=>new Set(rows.filter(r=>r.h===n.h).map(r=>r.truth)).size===2));
ok("whole-host rules fail on both hosts",native.every(n=>rows.some(r=>r.h===n.h&&r.foot!==r.truth)&&rows.some(r=>r.h===n.h&&r.geo!==r.truth)));
ok("native domain exclusions not silently filled",metrics(rows).han.excluded.join()==="奎17"&&metrics(rows).yuan.excluded.join()==="柳13,柳14");
ok("common domain 28 labels",common.length===28);
ok("all native cutoffs lie within their own widths",input.every(x=>x.hanBoundary<=x.hanWidth&&x.songBoundary<x.songWidth&&x.yuanBoundary<x.yuanWidth));
ok("Han Song Yuan thresholds not fixed across records",anchors.every(x=>x.han>x.song&&x.song>x.yuan));
ok("83-year rule size compatible with greater-than-three remark",timing.conditionalShift>3&&timing.conditionalShift<4);
return {scope:"T1308 724 attributed solar term/day ordinal labels, palace associations following Kotyk 2018 Table1 and 999 note, not explicit planetary palace records. Name-number comparison across distinct historical coordinates only. Han 1-based discrete grid; Song and Yuan continuous local degrees conservative d<width (exact end excluded), no shared epoch, no physical residual. T1308 row text has unrelated anomalies and explicit 365.25 warning; only two contiguous sections used. Not blind independent historical observation or empirical accuracy.",input,native,rows,common,metrics:metrics(rows),commonMetrics:metrics(common),anchors,timing,checks};
}
console.log(JSON.stringify(experiment([{"h":"奎","hanWidth":16,"hanBoundary":5,"songWidth":17.75,"songBoundary":3.5,"yuanWidth":17.87,"yuanBoundary":1.7363,"earlier":"鱼","later":"羊"},{"h":"柳","hanWidth":15,"hanBoundary":9,"songWidth":14.25,"songBoundary":7.5,"yuanWidth":13,"yuanBoundary":3.868,"earlier":"蟹","later":"狮"}]),null,2));
