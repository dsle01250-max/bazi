function run(){
 const mod=(x,n)=>(x%n+n)%n,R=n=>Array.from({length:n},(_,i)=>i),checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 const runs=[];
 for(const n of [12,360]){
  const L=(a,u,v,e)=>mod(a+e*(v-u),n),ch=(d,a,w,e)=>{let D=L(0,d,0,e),E=L(0,a,D,e),Q=L(0,E,w,e);return {D,E,Q}},ar=(d,s,j,m,e)=>{let F=L(0,0,d,e),D=L(0,d,0,e);return {F,D,love:L(0,F,D,e),need:L(0,D,F,e),capt:L(0,s,F,e),vict:L(0,D,j,e),valor:L(0,m,F,e)}};
  let phases=[],gateModels=[],pair=new Map(),pairD=new Set(),single=new Map(),nativeInvariant=0,all=true,arOK=true,wrong=0;
  for(const d of R(n)){
   const p=ar(d,1,2,3,1),q=ar(d,1,2,3,-1);
   arOK&&=p.love===q.love&&p.need===q.need&&p.love===mod(-2*d,n)&&p.need===mod(2*d,n)&&p.capt===mod(d-1,n)&&q.capt===mod(d+1,n)&&p.vict===mod(d+2,n)&&q.vict===mod(d-2,n);
   const frozen=L(0,p.F,p.D,-1);wrong+=+(frozen===q.love);
   phases.push({d,day:p,night:q,frozenFirstStageNightLove:frozen});
   for(const a of R(n)){
    const w=mod(7,n),p=ch(d,a,w,1),q=ch(d,a,w,-1);
    all&&=mod(p.E+p.Q,n)===w&&mod(q.E-q.Q,n)===w&&mod(p.E+q.E,n)===mod(-2*d,n)&&mod(p.Q+q.Q,n)===mod(2*a,n);
    nativeInvariant+=+(p.E===q.E);
    const key=[p.E,q.E,p.Q,q.Q].join(","),skey=[p.E,p.Q].join(",");
    pair.set(key,(pair.get(key)||0)+1);pairD.add(key+","+p.D);single.set(skey,(single.get(skey)||0)+1);
   }
  }
  const hist=x=>[...x.values()].reduce((o,v)=>(o[v]=(o[v]||0)+1,o),{});
  ck("arabic nested gates "+n,arOK&&wrong===4);
  ck("Chinese recursive telescoping "+n,all&&nativeInvariant===2*n);
  ck("Chinese paired outputs twofold "+n,pair.size===n*n/2&&Object.keys(hist(pair)).join()==="2"&&pairD.size===n*n);
  ck("single gate retains n-fold ambiguity "+n,single.size===n&&hist(single)[n]===n);
  // Gate-policy signatures (same anchor, independent signed arc). Father exception not treated as numeric threshold.
  const policies=[];for(const g0 of [0,1])for(const g1 of [0,1]){let match=0;for(const d of R(n))for(const e of [1,-1]){let x=mod(-2*d,n),y=mod(-2*d*(g0?e:1)*(g1?e:1),n);match+=+(x===y)}policies.push({innerReverses:!!g0,outerReverses:!!g1,match,total:2*n})}
  ck("equal parity policies indistinguishable on nested love "+n,policies.filter(x=>x.match===2*n).length===2);
  runs.push({n,phases,policy:policies,china:{fixedMercuryOffset:mod(7,n),pairedKeys:pair.size,pairedHist:hist(pair),pairedPlusSpirit:pairD.size,singleKeys:single.size,singleHist:hist(single),sameDayNightE:nativeInvariant,example:{day:ch(1,2,mod(7,n),1),night:ch(1,2,mod(7,n),-1),antipodeDay:ch(1+n/2,2+n/2,mod(7,n),1),antipodeNight:ch(1+n/2,2+n/2,mod(7,n),-1)}}});
 }
 return {scope:"A normalized zero by common translation; symbolic modular address n=12 or integer degree n=360. Chinese fixed Mercury offset 7 is a synthetic control; other values follow exact telescoping. H appearance palace treated as independent fixed input under gate flip, not necessarily Venus. Lingtai fortune missing explicit endpoint in electronic text not imputed; father special gate not assumed same. No historical dates, no historical continuous Chinese coordinate assertion.",runs,checks}
}
console.log(JSON.stringify(run(),null,2));
