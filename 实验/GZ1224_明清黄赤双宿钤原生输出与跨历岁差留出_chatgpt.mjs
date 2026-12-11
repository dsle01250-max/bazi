function run(){
const a=(d,m=0,s=0)=>3600*d+60*m+s,W=a(360),mod=x=>(x%W+W)%W;
const names=["降娄","大梁","实沈","鹑首","鹑火","鹑尾","寿星","大火","析木","星纪","玄枵","娵訾"];
const e=[["斗",9,5,3],["牛",9,28,54],["女",10,6,35],["虚",10,18,14],["危",10,28,13],["室",11,18,20],["壁",0,4,1],["奎",0,17,17],["娄",0,28,46],["胃",1,11,46],["昴",1,24,47],["毕",2,3,16],["参",2,17,14],["觜",2,18,35],["井",3,0,8],["鬼",4,0,33],["柳",4,5,9],["星",4,22,9],["张",5,0,32],["翼",5,18,36],["轸",6,5,36],["角",6,18,39],["亢",6,29,14],["氐",7,9,54],["房",7,27,48],["心",8,2,34],["尾",8,10,7],["箕",8,25,43]];
const q=[["斗",9,5,39],["牛",10,0,3],["女",10,6,53],["虚",10,18,0],["危",10,26,41],["室",11,11,34],["壁",11,28,34],["奎",0,9,25],["娄",0,23,32],["胃",1,5,36],["昴",1,21,21],["毕",2,1,45],["参",2,18,19],["觜",2,18,43],["井",3,0,7],["鬼",4,2,56],["柳",4,5,17],["星",4,17,21],["张",4,23,9],["翼",5,10,28],["轸",5,29,6],["角",6,16,26],["亢",6,28,10],["氐",7,7,29],["房",7,24,10],["心",7,29,38],["尾",8,5,47],["箕",8,25,5]];
const make=rows=>rows.map(([name,p,d,m])=>({name,palace:names[p],lon:a(p*30+d,m)})).sort((x,y)=>x.lon-y.lon);
const E=make(e),Q=make(q),shift=(rows,year)=>rows.map(x=>({...x,lon:mod(x.lon+51*(year-1628))})).sort((x,y)=>x.lon-y.lon);
const loc=(rows,x)=>{x=mod(x);let p=rows.findLast(z=>z.lon<=x)||rows.at(-1);return {name:p.name,offset:mod(x-p.lon)}};
const widths=rows=>rows.map((x,i)=>({name:x.name,width:mod(rows[(i+1)%rows.length].lon-x.lon)}));
const pair=rows=>rows.find(x=>x.name==="觜").lon-rows.find(x=>x.name==="参").lon;
const cases=[loc(E,a(234,33,24)),loc(E,a(212))];
const source1684=[["室",10,57],["娄",0,27],["昴",5,12],["觜",10,38],["井",29,5],["星",7,4],["翼",10,37],["角",10,34],["房",1,39],["箕",3,10],["牛",0,23],["危",1,0]];
const source1744=[["室",10,5,47],["奎",11,8,52],["昴",4,9,39],["参",8,55,15],["井",28,16,50],["星",6,17,1],["翼",9,48,17],["角",9,43,39],["房",0,37,35],["箕",2,19,13],["斗",23,24,18],["危",0,12,44]];
const compare=(year,source)=>source.map(([name,d,m,s=0],i)=>{const pred=loc(shift(E,year),a(i*30));return {palace:names[i],source:name,sourceOffset:a(d,m,s),pred:pred.name,predOffset:pred.offset,match:pred.name===name,residual:pred.name===name?pred.offset-a(d,m,s):null}});
const comparisons=[{year:1684,rows:compare(1684,source1684)},{year:1744,rows:compare(1744,source1744)}].map(x=>({...x,nameMatches:x.rows.filter(r=>r.match).length,maxResidual:Math.max(...x.rows.filter(r=>r.match).map(r=>Math.abs(r.residual)))}));
const star=(name,year)=>shift(E,year).find(x=>x.name===name).lon;
const bull={at1628:star("牛",1628),pred1670:star("牛",1670),prior1670:a(299,30),pred1684:star("牛",1684),source1684:a(300)-a(0,23)};
const dot={epochAssumed:1744,zi1:a(80,7,18),zi2:a(80,0,51),shen3:a(79,52,44),shen1:a(81,6,45),zi1ra:a(80,15,8),shen3ra:a(80,48,0),shen1ra:a(81,58,5),predZi:star("觜",1744),predOldShen:star("参",1744),sourceNewShen:a(90)-a(8,55,15)};
const checks={both28:E.length===28&&Q.length===28,allUnique:new Set(E.map(x=>x.name)).size===28&&new Set(Q.map(x=>x.name)).size===28,partitionE:widths(E).reduce((s,x)=>s+x.width,0)===W,partitionQ:widths(Q).reduce((s,x)=>s+x.width,0)===W,caseDi:cases[0].name==="氐"&&cases[0].offset===a(14,39,24),caseKang:cases[1].name==="亢"&&cases[1].offset===a(2,46),pairE:pair(E)===a(1,21),pairQ:pair(Q)===a(0,24),uniformShiftCannotSwap:pair(shift(E,1744))===pair(E),bull1670:bull.prior1670-bull.pred1670===18,bull1684:bull.source1684-bull.pred1684===-276,dotNewShen:dot.shen1-dot.sourceNewShen===120,cross1684:comparisons[0].nameMatches===12,cross1744:comparisons[1].nameMatches===11,dotOldConflict:dot.shen3-dot.predOldShen===3608};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"Electronic native tables, palace 0 spring equinox; Shen palace = Shishen starts 60 degrees. Ecliptic only 51 arcsec/year uniform shift; 1670 bull conditional prior anchor from prior receipt (not new original reading); Dot unverified transcription 1744 epoch conditional, no RA propagation claimed. No star identity forced from label. Source Qing comparison uses Shidian CADAL reading.",E,Q,widthsE:widths(E),widthsQ:widths(Q),cases,comparisons,bull,dot,checks};
}
console.log(JSON.stringify(run(),null,2));
