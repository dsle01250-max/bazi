function run(){
 const L=[4,9,2,3,5,7,8,1,6],lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]],ring=[7,6,3,0,1,2,5,8],mod=(x,n)=>(x%n+n)%n;
 const sums=a=>lines.map(l=>l.reduce((s,i)=>s+a[i],0)),magic=a=>sums(a).every(x=>x===15), opposite=a=>[[0,8],[1,7],[2,6],[3,5]].every(([i,j])=>a[i]+a[j]===10);
 const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 let permCount=0,sol=[];function perm(a,left){if(!left.length){permCount++;if(magic(a))sol.push(a);return;}for(let i=0;i<left.length;i++)perm([...a,left[i]],left.filter((_,j)=>j!==i))}perm([],Array.from({length:9},(_,i)=>i+1));
 const rot=(a,k,mirror=false)=>{let b=a.slice();ring.forEach((p,i)=>b[ring[mod((mirror?-i:i)+k,8)]]=a[p]);return b};
 const D4=Array.from({length:4},(_,i)=>[rot(L,2*i),rot(L,2*i,true)]).flat();ok("all permutations",permCount===362880&&sol.length===8);ok("D4 exactly",new Set(D4.map(x=>x.join())).size===8&&sol.every(a=>D4.some(b=>a.join()===b.join()))&&sol.every(a=>a[4]===5&&opposite(a)));
 const ringStates=Array.from({length:8},(_,k)=>{let a=rot(L,k);return{k,a,sums:sums(a),magic:magic(a),opposite:opposite(a)}});
 const fly=Array.from({length:9},(_,k)=>{let a=L.map(x=>1+mod(x-1+k,9));return{k,a,sums:sums(a),magic:magic(a),center:a[4],posFive:a.indexOf(5)}});
 ok("even ring only",ringStates.filter(x=>x.magic).map(x=>x.k).join()==="0,2,4,6"&&ringStates.every(x=>x.opposite));ok("numeric fly only identity magic",fly.filter(x=>x.magic).length===1&&new Set(fly.map(x=>x.posFive)).size===9);
 const dirs=[1,8,3,4,9,2,7,6],wind=Array.from({length:8},(_,s)=>Array.from({length:8},(_,w)=>({s,w,source:dirs[s],incoming:dirs[w],relative:mod(w-s,8),status:w===s?"same":mod(w-s,8)===4?"opposite":"other"}))).flat();
 ok("relative reading",wind.filter(x=>x.status==="same").length===8&&wind.filter(x=>x.status==="opposite").length===8&&wind.every(x=>(x.relative===0)===(x.status==="same")));
 const seasonMaps=8**4,soil=Array.from({length:360},(_,d)=>d%90>=72),hit=(a,b)=>a.filter((x,i)=>x&&b[i]).length;
 let best=0, worst=360,centerCounts=new Set();for(let id=0;id<seasonMaps;id++){let m=id;const s=Array.from({length:4},()=>{let k=m%8;m=Math.floor(m/8);return D4[k]});const x=Array.from({length:360},(_,d)=>s[Math.floor(d/90)].indexOf(1+mod(d,9))===4);const n=x.filter(Boolean).length;centerCounts.add(n);const h=hit(x,soil);best=Math.max(best,h);worst=Math.min(worst,h)}
 ok("season conjugation invariant",best===8&&worst===8&&[...centerCounts].join()==="40");
 let phases=[];for(let a=0;a<5;a++)for(let b=0;b<5;b++){const mask=Array.from({length:90},(_,d)=>Math.floor(d/9)===(d<45?a:5+b));const end=Array.from({length:90},(_,d)=>d>=72),split=Array.from({length:90},(_,d)=>d%45>=36);phases.push({a,b,end:hit(mask,end),split:hit(mask,split),adjacent:a===4&&b===0})}
 ok("two independently phased halves",Math.max(...phases.map(x=>x.end))===9&&Math.max(...phases.map(x=>x.split))===18&&phases.filter(x=>x.adjacent).length===1);
 const annual=[46,46,46,45,46,46,46,45];let t=0;const clock=annual.map((n,i)=>{let st=t;t+=n;return{sector:i,palace:dirs[i],start:st,end:t,dayPhase:st%9}});
 const years=Array.from({length:4},(_,y)=>({y,continuous:mod(366*y,9),reset:0}));ok("three-year 366 clock return",t===366&&years[3].continuous===0);
 return {scope:"Abstract Lo Shu permutations and conditional time models; no claims of ancient entire-square numeric movement or actual meteorological effect. Wind same/opposite uses text only; other 6 unclassified. D4 seasonal conjugation uses numeric visit d mod9 and fixed center. 90-day two half cycles model assumed 9-day slots.",checks,permCount,sol,D4,ringStates,fly,wind,seasonMaps,best,worst,centerCounts:[...centerCounts],phases,clock,years};
}
console.log(JSON.stringify(run(),null,2));
