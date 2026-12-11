// IR081. Conditional normalized phase comparison, not historical ephemeris reconstruction.
const mod=(x,m=360)=>(x%m+m)%m,F=Math.floor,deg=(s,d,m=0,z=0)=>30*s+d+m/60+z/3600;
const P={
 Mars:{k:deg(10,7,8),d:deg(1,25,32),v:10/19-10/(73*60),ap:120,sh:[0,58,117,174,228,279,325,365,393,400,368,249,0],ma:[0,29,57,85,109,124,130],vel:31+26/60,ms:1/5,ss:1/5},
 Mercury:{k:deg(8,29,33),d:deg(4,3,27),v:87/28-1/(38*60),ap:210,sh:[0,41,81,117,150,178,199,212,212,195,155,89,0],ma:[0,12,21,28,33,35,36],vel:59+8/60,ms:2/5,ss:6/5,inner:true},
 Jupiter:{k:deg(7,2,16),d:deg(0,26,18),v:1/12-1/(70*60),ap:180,sh:[0,25,47,68,85,98,106,108,102,89,66,36,0],ma:[0,14,27,39,48,55,57],vel:5,ms:1/30,ss:1/3},
 Venus:{k:deg(7,20,9),d:deg(1,14,2),v:3/5+3/181,ap:90,sh:[0,63,126,186,246,302,354,402,440,461,443,326,0],ma:[0,6,11,13,14,15,15],vel:59+8/60,ms:2/5,ss:1/4,inner:true},
 Saturn:{k:deg(9,15,21),d:deg(7,15,42),v:1/30+1/(156*60),ap:240,sh:[0,15,28,39,48,54,57,57,53,45,33,18,0],ma:[0,19,40,60,77,89,93],vel:2,ms:1/75,ss:2/5}
};

const C=365.25,vSun=1-1/70-1/9000;
const stations={Mars:163,Mercury:145,Jupiter:125,Venus:167,Saturn:113};
// Takezako 2020 appendix 3 read-off. null = absent, never imputed.
const meio={
 Jupiter:{d:[17,113,28,41,41,28,113,17],r:[3,4],s:[2,5],ang:[3.5,18,0,-5.5,-5.5,0,21,3.5],total:null,w:1},
 Mars:{d:[72,120,94,60,13,31,31,13,60,94,120,72],r:[5,6],s:[4,7],ang:[null,71,60.25,37.5,0,-14.5,-14,0,37.5,60.25,71,null],total:null,w:1},
 Saturn:{d:[18,83,38,50,50,38,83,18],r:[3,4],s:[2,5],ang:[2,7.5,0,-2.5,-3,0,7.5,2],total:13.5,w:1},
 Venus:{d:[42,177,49,8,16,16,8,49,177,42],r:[4,5],s:[3,6],ang:[50.5,212,38.5,0,-9,-9,0,38.5,212,50.5],total:584,w:0},
 Mercury:{d:[17,17,10,3,11,11,3,10,17,17],r:[4,5],s:[3,6],ang:[34,22,7.5,0,-5.5,-5.5,0,7.5,22,34],total:116,w:0}
};
// Column order: Meio, Qiyao, Dayan, Wuji. Use printed totals only.
const totals={Jupiter:[[398,null],[398.5,33.60],[398.88,33.63],[398.87,33.62]],Mars:[[780,null],[780,413],[779.94,414],[779.93,414.67]],Saturn:[[378,13.5],[378,12],[378.09,13.11],[378.08,13.65]],Venus:[[584,584],[584,584],[583.89,583.89],[583.67,583.67]],Mercury:[[116,116],[116,116],[115.88,115.88],[115.88,115.88]]};
function interp(tab,x){let i=Math.min(tab.length-2,F(x/15));return (tab[i]+(tab[i+1]-tab[i])*(x-i*15)/15)/10}
function sh(p,k){k=mod(k);return interp(p.sh,Math.min(k,360-k))*(k<=180?1:-1)}
function ma(p,k){k=mod(k);let h=k%180;return interp(p.ma,Math.min(h,180-h))*(k<180?1:-1)}
const range=a=>[Math.min(...a),Math.max(...a)],sum=a=>a.reduce((s,x)=>s+x,0);
const rows=Object.entries(meio).map(([name,a])=>{
 const p=P[name],T=sum(a.d),relative=p.inner?p.v:vSun-p.v,Ti=360/relative;
 const b=[0];for(const d of a.d)b.push(b.at(-1)+d);
 const left=b[a.r[0]]/T,right=b[a.r.at(-1)+1]/T,lo=b[a.s[0]]/T,hi=b[a.s.at(-1)+1]/T,cutoff=stations[name];
 const samples=720,starts=[],ends=[],counts=[],mismatch=[],outside=[],missing=[],stateCounts=Array(samples).fill(0);
 for(let M0=0;M0<360;M0+=5){
  let first=-1,last=-1,n=0,mis=0,ex=0,miss=0;
  for(let j=0;j<samples;j++){
   const f=(j+.5)/samples,t=f*Ti,k=360*f,m=mod(M0+t*(p.inner?vSun:p.v)),mid=m+sh(p,k)/2,mc=ma(p,p.ap-mid);
   const k2=mod(k-mc),retro=Math.min(k2,360-k2)>=cutoff,ref=f>=left&&f<right;
   if(retro){if(first<0)first=j;last=j;n++;stateCounts[j]++}
   if(ref!==retro)mis++;
   if(retro&&(f<lo||f>=hi))ex++;
   if(ref&&!retro)miss++;
  }
  starts.push((first+.5)/samples);ends.push((last+.5)/samples);counts.push(n);mismatch.push(mis);outside.push(ex);missing.push(miss);
 }
 const known=sum(a.ang.filter(x=>x!==null)),complete=a.ang.every(x=>x!==null);
 return {name,T,Ti,retroDays:sum(a.r.map(i=>a.d[i])),stationDays:sum(a.s.map(i=>a.d[i])),retroInterval:[left,right],stationEnvelope:[lo,hi],indNoMandaRetroDays:Ti*(360-2*cutoff)/360,indRetroDaysRange:range(counts).map(x=>x*Ti/samples),indRetroStartFraction:range(starts),indRetroEndFraction:range(ends),mismatchBinsPer720:range(mismatch),mismatchMeanFraction:sum(mismatch)/(samples*mismatch.length),outsideStationEnvelopeBins:range(outside),missingChineseRetroBins:range(missing),stationEnvelopeCompatibleInitials:outside.filter((x,i)=>x===0&&missing[i]===0).length,phaseUncertainBins:stateCounts.filter(x=>x>0&&x<72).length,phaseAlwaysRetroBins:stateCounts.filter(x=>x===72).length,stageAngleKnownSum:known,stageAngleMissing:a.ang.filter(x=>x===null).length,stageSumClosure:complete?known-(T-a.w*C):null,printedTotal:a.total,closure:totals[name].map(([t,l])=>({days:t,displacement:l,residual:l===null?null:l-(t-a.w*C)}))};
});
console.log(JSON.stringify({scope:'conditional stage-duration vs frozen Indian station predicate; common normalized mean conjunction, 72 arbitrary initial mean longitudes; no historical dates or phases fitted',sourceBlob:'da0576d55323f2c5195f6f37ff832b900665f0a1',samplesPerCycle:720,initialLongitudes:72,meio,rows,sourceLiteral:{Jupiter:{days:114*2+27*2+82.5+32,approximatePrintedCycle:399,appendixCycle:398.5},Mars:{days:274*2+13*2+62+144,approximatePrintedCycle:780,visibleDisplacement:162.5+172.5-20,appendixVisibleDisplacement:162.5*2-20},Saturn:{days:83*2+37*2+100+38,printedCycle:378},Venus:{specifiedDays:226*2+8*2+84,printedCycle:584,unallocatedDays:584-(226*2+8*2+84)},Mercury:{days:27*2+3*2+22+34,printedCycle:116}}},null,2));
