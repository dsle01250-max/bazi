// GZ784 source-defined arrays, see evidence
function run(){
 const check=[],ck=(k,v)=>{if(!v)throw Error(k);check.push(k)},mod=(x,n)=>(x%n+n)%n,pal=n=>1+mod(n-1,9);
 const A=["罗睺","土","水","金","日","火","计都","月","木"],F=["计都","火","木","月","土","罗睺","日","金","水"],V=["日","月","火","罗睺","木","土","水","计都","金"],duration=[6,10,7,18,16,19,17,7,20],P=["坎","坤","震","巽","中","乾","兑","艮","离"];
 const affin=(B)=>{const all=[];for(const m of [1,2,4,5,7,8])for(let s=0;s<9;s++){const n=A.filter((x,i)=>x===B[mod(m*i+s,9)]).length;all.push({m,s,n})}const best=Math.max(...all.map(x=>x.n));const dihedral=all.filter(x=>[1,8].includes(x.m));return {best,winners:all.filter(x=>x.n===best),dihedralBest:Math.max(...dihedral.map(x=>x.n)),all}};
 const gender=affin(F),india=affin(V);
 ck("female is not affine reindexing of male",gender.best<9);
 ck("Vimshottari not affine identity-preserving reindexing of Tang sequence",india.best<9);
 ck("Vimshottari nonuniform 120 years",duration.reduce((x,y)=>x+y,0)===120&&new Set(duration).size>1);
 const rows=Array.from({length:99},(_,i)=>{const age=i+1,t=pal(age),male=pal(2-i),female=pal(8+i);return {age,t,palace:P[t-1],tang:A[t-1],korea:A[t-1],femaleDao:F[t-1],avoidStartMale:male,avoidStartFemale:female,avoidTargetMale:pal(5+5-male),avoidTargetFemale:pal(5+5-female)}});
 ck("Korean direct nine-palace age 54 example and all 99 reconstructed labels",rows[53].palace==="离"&&rows[53].korea==="木"&&rows.every(x=>x.tang===x.korea));
 ck("Korean 23 age avoid illness examples start male7 female3 and targets male3 female7",rows[22].avoidStartMale===7&&rows[22].avoidStartFemale===3&&rows[22].avoidTargetMale===3&&rows[22].avoidTargetFemale===7);
 ck("avoid targets exact opposite on Lo Shu and sum10",rows.every(x=>x.avoidStartMale+x.avoidTargetMale===10&&x.avoidStartFemale+x.avoidTargetFemale===10&&x.avoidStartMale+x.avoidStartFemale===10));
 const raw=Array.from({length:9},(_,i)=>i+1).map(n=>({n,male:pal(n+2),female:pal(3-n)})); // table male age1 8, female2 -> inverse encode for age at palace
 const tab=Array.from({length:9},(_,i)=>{let n=i+1;return {n,maleAgeResidue:pal(n+2),femaleAgeResidue:pal(3-n)}});
 ck("avoid printed first age-residue table agrees target not starting palace",tab.every(x=>rows[x.maleAgeResidue-1].avoidTargetMale===x.n&&rows[x.femaleAgeResidue-1].avoidTargetFemale===x.n));
 const pairs=Array.from({length:9},(_,i)=>({male:A[i],female:F[i],femaleIndex:A.indexOf(F[i])+1}));
 const pos=[4,9,2,3,5,7,8,1,6],coords=Object.fromEntries(pos.map((n,i)=>[n,[i%3,Math.floor(i/3)]]));
 const geo=[];for(let r=0;r<4;r++)for(let reflect=0;reflect<2;reflect++){let n=0;for(let i=1;i<=9;i++){let [x,y]=coords[i];if(reflect)x=2-x;for(let k=0;k<r;k++)[x,y]=[2-y,x];const j=pos[y*3+x];if(A[j-1]===F[i-1])n++}geo.push({r,reflect,n})}
 ck("female not geometric D4 symmetry since center sun maps to Saturn",Math.max(...geo.map(x=>x.n))<9&&F[4]!==A[4]);
 const nativeFive={"木":3,"火":9,"土":5,"金":7,"水":1};
 const phaseComparison=Object.entries(nativeFive).map(([star,n])=>({star,nativePalace:n,yearPalace:A.indexOf(star)+1}));
 ck("five planet native direction palace differs from annual nine-palace all five",phaseComparison.every(x=>x.nativePalace!==x.yearPalace));
 const polarity={early:[-1,-1,1,1,1,-1,-1,1,1],body:[-1,-1,1,-1,1,-1,-1,1,1],sleeve:[-1,-1,1,1,1,-1,1,1,1]};
 ck("body Venus negative vs early positive, sleeve Ketu positive vs body negative",polarity.early[3]!==polarity.body[3]&&polarity.body[6]!==polarity.sleeve[6]);
 return {scope:"Typed historical algorithm comparison; age index 1-based, not a historical birthday or civil-year conversion. Female order recovered from Dao table ages 11–19, periodic extension conditional. Indian received English translation, no ancient edition dating. Korean nine-palace avoidance uses explicit textual 23 cases and residue tables; distinguish OCR anomalies. No predictive claims.",check,A,F,V,duration,P,gender,india,rows,pairs,geo,tab,phaseComparison,polarity};
}
console.log(JSON.stringify(run(),null,2));
