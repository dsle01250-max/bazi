// GZ1212_康熙九年原历日躔双坐标牛女跨界与共同日序, frozen comparison widths.
console.log(JSON.stringify((function run(old){
const src=[[1,"己丑",1,8,"牛",1,38],[2,"庚寅",2,9,"牛",2,39],[3,"辛卯",3,10,"牛",3,40],[6,"甲午",6,13,"牛",6,43],[7,"乙未",7,14,"女",0,3],[8,"丙申",8,15,"女",1,4],[9,"丁酉",9,16,"女",2,5],[10,"戊戌",10,17,"女",3,6],[11,"己亥",11,18,"女",4,7],[12,"庚子",12,19,"女",5,8],[13,"辛丑",13,20,"女",6,9],[14,"壬寅",14,21,"女",7,10]];
const ms=86400000,anchor=Date.UTC(1670,0,21),cycle="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥";const mod=(n,m)=>(n%m+m)%m;
const jdn=t=>Math.floor(t/ms+2440587.5+0.5);
const gz=t=>{const n=mod(jdn(t)+49,60);return cycle[n%10]+branches[n%12]};
const rows=src.map(([d,dayStem,pD,pM,mansion,sD,sM])=>({d,date:new Date(anchor+(d-1)*ms).toISOString().slice(0,10),dayStem,computedStem:gz(anchor+(d-1)*ms),palace:"子",palaceArcmin:60*pD+pM,mansion,mansionArcmin:60*sD+sM,origin:60*(pD-sD)+pM-sM}));
const fit={牛:rows[0].origin,女:rows.find(r=>r.mansion==="女").origin},width=fit.女-fit.牛;
const errors=rows.map(r=>({d:r.d,residual:r.palaceArcmin-fit[r.mansion]-r.mansionArcmin}));
const increments=rows.slice(1).map((r,i)=>({from:rows[i].d,to:r.d,arcminPerDay:(r.palaceArcmin-rows[i].palaceArcmin)/(r.d-rows[i].d)}));
const before=rows.find(r=>r.d===6),after=rows.find(r=>r.d===7),num=fit.女-before.palaceArcmin,den=after.palaceArcmin-before.palaceArcmin;
const mid=(before.palaceArcmin+after.palaceArcmin)/2;
const oldCompare=old.slice(0,2).map((W,i)=>({frame:i===0?"GZ821 黄道":"GZ822 赤道",nativeAncientDegree:W,normalized360Arcmin:W*360/old[2]*60,residualVsKangxiArcmin:width-W*360/old[2]*60}));
const span=(Date.UTC(1730,0,21)-anchor)/ms;
const checks={sourceCount:rows.length===12,dates:rows.every(r=>r.dayStem===r.computedStem),offsets:fit.牛===-30&&fit.女===431,width:width===461,heldout:errors.filter(x=>x.d!==1&&x.d!==7).every(x=>x.residual===0),daily:increments.every(x=>x.arcminPerDay===61),crossing:num===58&&den===61,mid:mid===403.5,sixtyYear:span===21914&&span%60===14};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rows,span}));return {scope:"Selected legible solar cells from NCL-06340 zero-based pages 3/4; omitted other cells, no modern ephemeris run. Displayed minute offsets are exact in printed labels, not true physical stellar precision. Same coordinate orientation and sexagesimal degrees; possible ±1 minute difference of two rounded origins, no absolute longitude unless conventional zodiac anchor is accepted. Gregorian civil date mapped with independent calendar table; UTC JS date used only for day arithmetic, not historical Beijing UT. Interpolation within printed day assumes linear speed and local day length, no precise historical clock realization. Six-decade same Gregorian date counterexample only, not complete-four-pillar matched sample.",rows,fit,width,errors,increments,crossing:{num,den,fraction:num/den,hours:num/den*24,midPalace:mid,midMansion:mid<fit.女?"牛":"女",midMansionArcmin:mid-fit.牛},oldCompare,sixtyYear:{span,residue:span%60,original:gz(anchor),later:gz(Date.UTC(1730,0,21))},checks}})([6.9,7.2,365.2575]),null,2));
