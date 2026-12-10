function audit(){
const p=["日","月","火","水","木","金","土"],lords=[2,5,3,1,0,3,5,2,4,6,6,4],m=[4,1,0,5,8,6,10],ex=[0,1,9,5,3,11,6],f=[1,3,4,7,8,11],table=[[null,1,1,0,1,-1,-1],[1,null,0,1,0,0,0],[1,1,null,-1,1,0,0],[1,-1,0,null,0,1,0],[1,1,1,-1,null,-1,0],[-1,-1,0,1,0,null,1],[-1,-1,-1,1,0,1,null]];
const gen=m.map((a,i)=>{let S=new Set([...f.map(d=>(a+d)%12),ex[i]]),F=new Set([...S].map(d=>lords[d])),E=new Set(Array.from({length:12},(_,d)=>d).filter(d=>!S.has(d)).map(d=>lords[d]));return{a:p[i],S:[...S],F:[...F],E:[...E],row:p.map((_,j)=>i===j?null:Number(F.has(j))-Number(E.has(j)))}});
const rows=p.flatMap((a,i)=>p.flatMap((b,j)=>i===j?[]:[{a,b,gen:gen[i].row[j],expected:table[i][j]}]));
const asym=p.flatMap((a,i)=>p.flatMap((b,j)=>i<j&&table[i][j]!==table[j][i]?[{a,b,ab:table[i][j],ba:table[j][i]}]:[]));
const tf=d=>[1,2,3,9,10,11].includes((d%12+12)%12)?1:-1;
const compound=p.flatMap((a,i)=>p.flatMap((b,j)=>i===j?[]:Array.from({length:12},(_,d)=>({a,b,d,n:table[i][j],t:tf(d),c:table[i][j]+tf(d)}))));
const hist=Object.fromEntries([-2,-1,0,1,2].map(c=>[c,compound.filter(r=>r.c===c).length]));
const v=(n,s,h)=>n+(s-n)*(h-1)/h;
const speed=[0.7,0.8,0.9,1,1.1,1.3].map(h=>({H_over_R:h,n:0.1,s:1,velocity:v(0.1,1,h)}));
const conj=[[1,0.5],[0.5,1],[0.5,-0.5],[1,1]].map(([va,vb])=>({a:"月",b:"水",la:10,lb:20,va,vb,ab:table[1][3]+tf(0),ba:table[3][1]+tf(0),days:va===vb?null:10/(va-vb)}));
const boundary=[29.9,30.1].map(lb=>({la:29.8,lb,d:Math.floor(lb/30)-Math.floor(29.8/30),compound:table[1][3]+tf(Math.floor(lb/30)-Math.floor(29.8/30))}));
const checks={natural42:rows.length===42&&rows.every(r=>r.gen===r.expected),asym11:asym.length===11,tempSym:Array.from({length:12},(_,d)=>tf(d)===tf(-d)).every(Boolean),compound504:compound.length===504,all5:Object.values(hist).every(n=>n>0),sameCompoundDifferentConj:new Set(conj.map(r=>r.ab)).size===1&&new Set(conj.map(r=>r.days)).size===4,velocitySign:speed[0].velocity<0&&speed.at(-1).velocity>0,zeroVelocity:Math.abs(v(.1,1,.9))<1e-12,relationBoundary:boundary[0].compound!==boundary[1].compound};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return{scope:"Brihat Jataka Satya main variant, 7 luminaries not nine; sign-based symbolic directed relation; separate SS II.50-51 isolated normalized speed operator and VII.3-6 local linear conjunction; synthetic independent inputs not historical ephemeris or physical proof",p,lords,m,ex,f,gen,table,rows,asym,compound,hist,speed,conj,boundary,checks};
}
console.log(JSON.stringify(audit(),null,2));
