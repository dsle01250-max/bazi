function audit(){
const mod=(a,n)=>((a%n)+n)%n;
const gate=r=>r<12?0:r===12?1:r===13?2:3;
const run=(Y,num,den,years)=>{
 const K=years*24, days=Math.floor(K*num/den), byTerm=Array.from({length:24},()=>Array(15).fill(0)), byTerm60=Array.from({length:24},()=>Array(60).fill(0));
 const all=Array(15).fill(0), cross=Array.from({length:4},()=>Array(5).fill(0));let overflow=0,firstAligned=0;
 for(let k=0;k<K;k++){
  const a=Math.floor(k*num/den),b=Math.floor((k+1)*num/den),r=mod(a,15);
  byTerm[k%24][r]++;byTerm60[k%24][a%60]++;all[r]++;firstAligned+=+(r===0);
  for(let t=a;t<b;t++){
   let q=t-a,g=gate(t%15),h=q>=15?4:gate(q);
   cross[g][h]++;overflow+=+(h===4);
  }
 }
 const match=cross.reduce((v,a,i)=>v+a[i],0);
 const hists=byTerm.map(a=>({distinct:a.filter(x=>x>0).length,min:Math.min(...a),max:Math.max(...a),g:[a.slice(0,12).reduce((a,b)=>a+b,0),...a.slice(12)]}));
 const h60=byTerm60.map(a=>a.filter(x=>x>0).length);
 return{Y,years,days,K,firstAligned,all,overflow,match,cross,perTermDistinct:[Math.min(...hists.map(x=>x.distinct)),Math.max(...hists.map(x=>x.distinct))],perTermCountsRange:[Math.min(...hists.map(x=>x.min)),Math.max(...hists.map(x=>x.max))],perTerm60Distinct:[Math.min(...h60),Math.max(...h60)],term0:hists[0],term0phases:byTerm[0],term0phase60:byTerm60[0],endMod15:days%15,endMod60:days%60};
};
const four=run("四分",487,32,20),full=run("四分",487,32,80);
const three=run("三统",562120,1539*24,4617);
const base=Array.from({length:33},(_,k)=>({k,start:Math.floor(k*487/32),r:Math.floor(k*487/32)%15}));
const extraPositions=base.slice(0,-1).filter((x,i)=>base[i+1].start-x.start===16).map(x=>x.k);
const year4=Array.from({length:81},(_,y)=>({y,phase:Math.floor(y*1461/4)%15,sexagenary:Math.floor(y*1461/4)%60}));
const offsets=Array.from({length:15},(_,offset)=>{let m=0,n=0;for(let k=0;k<480;k++){let a=Math.floor(k*487/32),b=Math.floor((k+1)*487/32);for(let t=a;t<b;t++){if(t-a<15){n++;m+=+(gate((t+offset)%15)===gate(t-a))}}}return{offset,m,n}});
const x=extraPositions.map(k=>base[k+1].start-1),mo=Array.from({length:7},(_,j)=>Math.floor(j*487/7));
const shiftMatches=Array.from({length:487},(_,i)=>x.filter(a=>mo.includes(mod(a-i,487))).length);
return{four,full,three,base,extraPositions,year4,offsets,mo:{overflow:x,mo,intersect:x.filter(a=>mo.includes(a)),maxShiftMatch:Math.max(...shiftMatches),shiftMatches}};
}
console.log(JSON.stringify(audit(),null,2));
