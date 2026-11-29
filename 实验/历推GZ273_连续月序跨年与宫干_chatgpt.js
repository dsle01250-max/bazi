function experiment(){
 const mod=(x,n)=>((x%n)+n)%n;
 const F=(y,b)=>mod(2*y+2+mod(b-2,12),10);
 const chars="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥";
 const label=(s,b)=>chars[mod(s,10)]+branches[mod(b,12)];
 let count=0,eq=0,oldEq=0,carryEq=0,lagSame=0,leadSame=0,lagFrozenEq=0,leadFrozenEq=0,oldQMap=new Set(),yangParity=0,stepCounts={},badYear=0;
 for(let y=0;y<60;y++)for(let m=0;m<12;m++)for(let a=0;a<2;a++){
 const p=12*y+m,B=mod(m+2,12),G=mod(-m-a,12),Q=mod(p+2,60);
 const lag=p-(1-a),lead=p+a;
 const qLag=mod(lag+2,60),qLead=mod(lead+2,60);
 const lagM=mod(m+a-1,12),leadM=mod(m+a,12);
 const frozenLag=mod(12*y+lagM+2,60),frozenLead=mod(12*y+leadM+2,60);
 lagSame+=+(qLag===Q);leadSame+=+(qLead===Q);lagFrozenEq+=+(qLag===frozenLag);leadFrozenEq+=+(qLead===frozenLead);
 if(mod(1-G,12)!==mod(lagM+2,12)||mod(qLag,12)!==mod(lagM+2,12)||mod(qLead,12)!==mod(leadM+2,12))throw Error("coordinate");
 if(mod(Q,10)!==F(y,B))throw Error("five tiger");
 for(let h=0;h<12;h++){
  const M=mod(3-m-a-h,12),Msol=mod(G+3-h,12),old=mod(3-m-h,12);
  eq+=+(M===Msol);oldEq+=+(M===old);count++;
  const ys= y+Math.floor((m+a)/12);
  carryEq+=+(F(y,M)===F(ys,M));
  if(F(y,M)!==F(ys,M))badYear++;
  oldQMap.add([y%10,B,F(y,B),a,h].join(","));
  yangParity+=+(F(y,M)%2===M%2);
 }
 const step=mod(qLead-qLag,60);stepCounts[step]=(stepCounts[step]||0)+1;
 }
 const ex={y:2,m:11,a:1,h:8};const {y,m,a,h}=ex;
 const M=mod(3-m-a-h,12);
 const result={monthStates:60*24,count,eq,oldEq,carryEq,badYear,lagSame,leadSame,lagFrozenEq,leadFrozenEq,stepCounts,yangParity,oldQMap:oldQMap.size,example:{original:label(F(y,mod(m+2,12)),m+2),lag:label(F(y,mod(m+2,12)),m+2),lead:label(F(y+1,2),2),G:branches[mod(-m-a,12)],M:branches[M],actualYearPalace:label(F(y,M),M),advancedYearPalace:label(F(y+1,M),M),uncorrectedPalace:label(F(y,mod(3-m-h,12)),mod(3-m-h,12)),frozenMonthLead:label(F(y,2),2)}};
 if(count!==17280||eq!==count||oldEq!==8640||badYear!==720||lagFrozenEq!==1380||leadFrozenEq!==1380||stepCounts[1]!==1440||result.example.actualYearPalace!=="乙未"||result.example.advancedYearPalace!=="丁未")throw Error("regression");return result;
}
console.log(JSON.stringify(experiment(),null,2));
