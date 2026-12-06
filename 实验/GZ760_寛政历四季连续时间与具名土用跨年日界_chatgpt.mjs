import {readFileSync} from 'node:fs';
function run(nayin,old){
 const checks=[],ok=(k,v)=>{if(!v)throw Error(k);checks.push(k)},mod=(n,m)=>(n%m+m)%m, Y=y=>365.241622615342+0.00000043537*(y-133);
 // 1822 rows independently transcribed in secondary account. Day differences derive from lunar month lengths.
 const source=[["春",16,28,17,30,[8,7],[10,8],[2,1]],["夏",20,3,21,29,[0,5],[2,6],[5,7]],["秋",23,5,23,30,[4,2],[6,3],[9,4]],["冬",25,7,26,30,[8,0],[10,1],[1,2]]];
 const year=Y(1822),td=([b,k])=>b/12+k/100;
 const rows=source.map(([season,da,db,dc,len,ta,tb,tc])=>{const startDelta=db>=da?db-da:len-da+db,endDelta=dc>=db?dc-db:len-db+dc;const before=startDelta+td(tb)-td(ta),soil=endDelta+td(tc)-td(tb);return{season,source:[da,db,dc,len,ta,tb,tc],startDelta,endDelta,before,soil,month:before+soil,errorBeforeMinutes:(before-year/30)*1440,errorSoilMinutes:(soil-year/20)*1440,errorMonthMinutes:(before+soil-year/12)*1440}});
 ok("four source intervals have 12 civil-day start offset",rows.every(x=>x.startDelta===12));
 ok("all entry offsets equal 12+2/12+1/100",rows.every(x=>Math.abs(x.before-(12+2/12+1/100))<1e-10));
 ok("continuous scaled model fits within one 0.01-day mark",rows.every(x=>Math.abs(x.before-year/30)<.01&&Math.abs(x.soil-year/20)<.01&&Math.abs(x.month-year/12)<.01));
 ok("unscaled nominal 12 and 18 fail all four continuous offsets",rows.every(x=>Math.abs(x.before-12)>.01&&Math.abs(x.soil-18)>.01));
 const totals={civil:rows.reduce((s,x)=>s+x.endDelta,0),continuous:rows.reduce((s,x)=>s+x.soil,0),scaled:year/5,nominal:72};
 ok("civil total differs from continuous and nominal",totals.civil===74&&totals.continuous>73&&totals.continuous<74);
 const d=s=>Date.parse(s+"T00:00:00Z")/86400000, dates=[["1835-07-20","癸丑","辰四刻"],["1836-07-19","戊午","八ツ後"],["1838-07-20","己巳","date only"]], base=d(dates[0][0]),y=Y(1835), frac=(4*2-1)/24+4/100;
 const dated=dates.map(([date,pillar,time],i)=>{const jdn=d(date)+2440588,addr=mod(jdn+49,60),x=nayin.out.find(x=>x.i===addr),years=Number(date.slice(0,4))-1835,modelOffset=frac+years*y;return{date,pillar,time,jdn,addr,derived:x.pillar,n:x.n,element:x.computed,dayOffset:d(date)-base,modelOffset,modelCivilOffset:Math.floor(modelOffset),modelHour:mod(modelOffset,1)*24,alternateModelHour:mod(modelOffset+1/24,1)*24,alternateCivilOffset:Math.floor(modelOffset+1/24)}});
 ok("day pillar and 1838 anchor agree with frozen outputs",dated.every(x=>x.pillar===x.derived)&&dated[2].jdn===old.rows.find(x=>x.role==="historicalStart").jdn);
 ok("1835 conditional time anchor predicts both later civil dates",dated.every(x=>x.modelCivilOffset===x.dayOffset&&x.alternateCivilOffset===x.dayOffset));
 const rivals=[360,365,365.25,y].map(Y=>({Y,days:dated.map(x=>Math.floor(frac+(Number(x.date.slice(0,4))-1835)*Y)),match:dated.filter(x=>Math.floor(frac+(Number(x.date.slice(0,4))-1835)*Y)===x.dayOffset).length}));
 ok("360 and 365 fail 1838 while 365.25 survives",rivals[0].match===1&&rivals[1].match===2&&rivals[2].match===3);
 return {scope:"1822 secondary transcription, not original calendar. 1835 uncorrected electronic diary, 1836 printed transcription screenshot, 1838 frozen date. Fixed-Y model uses NAOJ approximate age formula and two conditional hour origins; not full Kansei reconstruction or historical time-zone conversion. 1836 八ツ後 is not scored as precise hour.",checks,year1822:year,year1835:y,rows,totals,dated,rivals};
}
const a=JSON.parse(readFileSync(new URL("../原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json",import.meta.url),'utf8'));
const b=JSON.parse(readFileSync(new URL("../原始证据/GZ759_天保九年土用日锚与纳音相位信息损失实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(a,b),null,2));
