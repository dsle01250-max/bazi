function run(){
 const L=["Mars","Venus","Mercury","Moon","Sun","Mercury","Venus","Mars","Jupiter","Saturn","Saturn","Jupiter"],mod=(x,n)=>(x%n+n)%n;
 const annual=[],rows=[],hist={};let signMatch=0,planetMatch=0,n=0,firstBad=[];
 for(let a=0;a<12;a++){
  const months=[],fine=[];
  for(let m=0;m<12;m++){let s=mod(a+m,12),z0=mod(9*s,12);const seq=[];
   for(let j=0;j<9;j++){let z=mod(z0+j,12);seq.push(L[z]);
    for(let k=0;k<3;k++){let p=mod(z+4*k,12);
     for(let l=0;l<9;l++){let q=mod(p+l,12),wrong=mod(9*p+l,12);for(let r=0;r<3;r++){let v=mod(q+4*r,12),w=mod(wrong+4*r,12);signMatch+=+(v===w);planetMatch+=+(L[v]===L[w]);n++;fine.push(L[v]);if(v!==w&&firstBad.length<4)firstBad.push({a,m,s,j,k,p,l,r,q,wrong,v,w,actual:L[v],competitor:L[w]})}}
    }
   }
   months.push({s,first:z0,monthLord:L[z0],nine:seq});
  }
  annual.push({a,yearLord:months[0].monthLord,months,sequence:fine.join(",")});
 }
 const periods=(arr)=>Array.from({length:arr.length},(_,i)=>i+1).filter(p=>arr.length%p===0&&arr.every((x,i)=>x===arr[i%p]));
 const yearSeq=annual.map(a=>a.yearLord),classes=Object.fromEntries([...new Set(yearSeq)].map(x=>[x,annual.filter(z=>z.yearLord===x).map(z=>z.a)]));
 const levelSizes=[12,108,324,2916,8748],seconds=31557600,levels=levelSizes.map((v,i)=>({v,sec:seconds/v,angleArcsec:1296000/v}));
 const offsets=[];for(let s=0;s<12;s++)for(let j=0;j<9;j++){const q=9*s+j,reset=9*s;let m=0;for(let d=0;d<108;d++)m+=+(L[(q+d)%12]===L[(reset+d)%12]);offsets.push({s,j,q,reset,same:m});}
 const offsetSummary=Array.from({length:9},(_,j)=>({j,match:[...new Set(offsets.filter(z=>z.j===j).map(z=>z.same))]}));
 const yearLordMatches=annual.filter(z=>L[z.a]===z.yearLord).map(z=>z.a);
 const example=annual[1].months[0];const check={yearFour:Object.keys(classes).length===4,eachThree:Object.values(classes).every(x=>x.length===3),yearPeriod:periods(yearSeq)[0]===4,sequenceFour:new Set(annual.map(z=>z.sequence)).size===4,months108:annual.every(z=>z.months.flatMap(m=>m.nine).length===108),ninePeriod:annual.every(z=>periods(z.months.flatMap(m=>m.nine))[0]===12),sourceExample:example.monthLord==="Saturn"&&example.nine.slice(0,3).join()==="Saturn,Saturn,Jupiter",rows:n===104976,signMatch:signMatch===34992,conservation:levels.every(x=>Math.abs(x.v*x.sec-seconds)<1e-6),nineSeconds:levels[1].sec===292200,thirdSeconds:levels[2].sec===97400,anchorZero:offsetSummary[0].match.join()==="108",anchorOther:offsetSummary.slice(1).every(z=>z.match.every(v=>v<108))};
 if(!Object.values(check).every(Boolean))throw Error(JSON.stringify({check,n,signMatch,planetMatch,classes,offsetSummary}));return {check,annual:annual.map(({sequence,...a})=>a),classes,yearSeq,yearLordMatches,sequenceClasses:new Set(annual.map(z=>z.sequence)).size,signMatch,planetMatch,n,firstBad,levels,offsets,offsetSummary};
}
console.log(JSON.stringify(run(),null,2));
