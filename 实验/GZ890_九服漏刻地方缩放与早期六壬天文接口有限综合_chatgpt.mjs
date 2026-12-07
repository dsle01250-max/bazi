import fs from 'node:fs';
const paths=[
  "原始证据/GZ888_崇天距子距中与昏晓双逆太阳地址及壁宿异文实际输出_chatgpt.json",
  "原始证据/GZ886_天门地户固定动态分层与昏晓中星原生接口实际输出_chatgpt.json",
  "原始证据/GZ889_景祐甲戌四锚赤道加时夜半与黄赤双合同实际输出_chatgpt.json"
];
function run(base,orientation,anchor){
const sites=[["南海",15,54],["衡岳",25,56],["岳台",35,60],["和林",45,64],["铁勒",55,70],["北海",65,82],["大都",40.75,62]],F=base.sum.F,P=base.sum.P,checks=[],ok=(b,s)=>{if(!b)throw Error(s);checks.push(s)};
const overlap=(a,b,c,d)=>Math.max(0,Math.min(b,d)-Math.max(a,c)),diff=(a,b,c,d)=>b-a+d-c-2*overlap(a,b,c,d);
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
const records=sites.map(([name,pole,sDay])=>{
const winterNight=sDay,summerNight=100-sDay,delta=winterNight-summerNight,scale=delta/20;
const rows=base.native.map((x,i)=>{
const summer=i>=6&&i<18,correction=200*x.d/F*scale,night=summer?summerNight+correction:winterNight-correction,day=100-night,twilightNight=night-5,dawn=7.2*twilightNight,dusk=1440-dawn,distZ=300*(F*twilightNight/200)/8698,distM=P/2-distZ;
const baseDawn=7.2*(100-x.day-5),baseDusk=1440-baseDawn;
return {term:x.term,night,day,dawn,dusk,distZ,distM,fixedMismatch:diff(dawn,dusk,300,1020),baseMismatch:diff(dawn,dusk,baseDawn,baseDusk),dawnShift:dawn-baseDawn,seasonalScaleIdentity:day-(50+(x.day-50)*scale)};
});
return {name,poleAncient:pole,summerDayRecorded:sDay,winterNightAssumed:winterNight,summerNightRecorded:summerNight,deltaAssumed:delta,scale,meanFixedMismatch:mean(rows.map(x=>x.fixedMismatch)),maxFixedMismatch:Math.max(...rows.map(x=>x.fixedMismatch)),meanBaseMismatch:mean(rows.map(x=>x.baseMismatch)),rows};
});
const pair=records.find(x=>x.name==="北海"),south=records[0],ref=records[2];const sum={sites:records.length,rows:records.length*24,orientationPairs:orientation.sum.dayNightDirections,orientationDenominator:orientation.sum.dayNightPairs,anchorDawnRMS:anchor.sum.rms.errDawn,fullDualSolsticeRecords:0,summerDawnRange:[pair.rows[12].dawn,south.rows[12].dawn],winterDawnRange:[south.rows[0].dawn,pair.rows[0].dawn],maxScaleIdentityError:Math.max(...records.flatMap(s=>s.rows.map(x=>Math.abs(x.seasonalScaleIdentity))))};
ok(base.native.length===24,"reuse 24 frozen phases");ok(records.every(x=>Math.abs(x.rows[12].day-x.summerDayRecorded)<1e-8),"summer input reproduced by construction");ok(records.every(x=>Math.abs(x.rows[0].night-x.winterNightAssumed)<1e-8),"winter is conditional reflection only");ok(sum.maxScaleIdentityError<1e-9,"affine equivalent at symmetric endpoints");ok(ref.rows.every(x=>x.baseMismatch<1e-8),"scale 1 identity");ok(records.every(x=>x.rows.every(y=>y.dawn>=0&&y.dusk<=1440&&y.dawn<y.dusk)),"all example intervals within range");ok(orientation.sum.dayNightDirections===76,"reuse direction result without multiplying samples");ok(sum.fullDualSolsticeRecords===0,"no independent double solstice measurements");
return {scope:"Yuan summer records injected into Song formula; winter symmetry hypothesis, not Song observed regional data; no actual historical chart",records,sum,checks};
}
console.log(JSON.stringify(run(...paths.map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
