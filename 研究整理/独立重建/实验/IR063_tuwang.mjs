// IR063: integer arithmetic, no fit; source constants in report.
const rows=[
 {name:'Jingchu',D:1843*12,Y:(365*1843+455)*12,q:15*1843*12+402*12+11,offset:18*1843*12+483*12+6,anchor:'four starts'},
 {name:'Yuanjia',D:304*24,Y:(365*304+75)*24,q:15*304*24+66*24+11,offset:18*304*24+79*24+18,anchor:'three starts explicit; fourth conditional'},
 {name:'Xinghe',D:16860*24*5,Y:(365*16860+4117)*120,q:(15*16860*24+3684*24+1)*5,offset:18*16860*120+4420*120+18*5+2,anchor:'four starts'},
 {name:'Shoushi',D:2000000,Y:3652425*200,q:15*2000000+2184*200+75,offset:3*2000000+436*200+175,anchor:'preceding middle qi'}
];
const out=rows.map(r=>{let eff=r.name==='Shoushi'?r.q+r.offset:r.offset;return {...r,yearDays:r.Y/r.D,stepDays:r.q/r.D,effectiveDays:eff/r.D,idealDays:r.Y/(20*r.D),errorSeconds:(20*eff-r.Y)*4320/r.D,exact:20*eff===r.Y,qiClosure:24*r.q===r.Y,fiveEqual:20*eff===r.Y,nonEarthDays:(r.Y/4-eff)/r.D,normalizedEarth:360*eff/r.Y}});
const x=rows[2],w=27*x.D+6631*120+6*5+3,quarter=91*x.D+5244*120+6*5;
const alt={offsetDays:w/x.D,quarterDays:quarter/x.D,directVsWinterSeconds:(3*x.q-x.offset-w)*86400/x.D,winterVsIdealSeconds:(40*w-3*x.Y)*2160/x.D,quarterExact:4*quarter===x.Y};
const y=rows[1],rainLocal=5703%608,era=Math.floor(5703/608)%6,mod=(a,n)=>(a%n+n)%n,label=i=>'甲乙丙丁戊己庚辛壬癸'[mod(i,10)]+'子丑寅卯辰巳午未申酉戌亥'[mod(i,12)];
const dates=[];for(let year=443;year<=461;year++)for(let k=0;k<4;k++){let start=(rainLocal+year-443)*y.Y+(6*k-1)*y.q,soil=start-y.offset,fixed=start-18*y.D;dates.push({year,k,explicit:k!==2,startLabel:label(Math.floor(start/y.D)+10*era),soilLabel:label(Math.floor(soil/y.D)+10*era),fixed18Label:label(Math.floor(fixed/y.D)+10*era),soilRemainder:mod(soil,y.D),changed:Math.floor(soil/y.D)!==Math.floor(fixed/y.D)});}
const candidates=Array.from({length:11},(_,i)=>[i+1,11-i,18]).filter(a=>a[1]>0);
const checks={jingchuExact:out[0].exact,yuanjiaExact:out[1].exact,xingheExact:out[2].exact,shoushiExact:out[3].exact,allQiClosure:out.every(r=>r.qiClosure),xingheAlternateExact:alt.winterVsIdealSeconds===0,xingheQuarterExact:alt.quarterExact,xingheDirectAlternateExact:alt.directVsWinterSeconds===0,fixed18AlwaysSame:dates.every(r=>!r.changed),hiddenStemUnique:candidates.length===1};
console.log(JSON.stringify({scope:'native mean qi; Xinghe literal discrepancy retained; Yuanjia autumn conditional; dates are predictions, not attested calendars; common anchor only in normalized interval comparison',out,alt,summary:{boundaries:dates.length,explicit:dates.filter(r=>r.explicit).length,changed:dates.filter(r=>r.changed).length,explicitChanged:dates.filter(r=>r.explicit&&r.changed).length},dates,candidates,checks},null,2));
