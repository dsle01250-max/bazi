// GZ47 Node-compatible; same arithmetic as V8 experiment
const S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",m=(n,d)=>(n%d+d)%d;
let A=[..."角室星牛参心胃"],P=[..."角室星箕参心胃"],B=[..."室星牛参心胃角"],X=[..."虚鬼箕毕氐奎翼"];
let stats={A:0,P:0,B:0,X:0,shift:0,hours:0,cont:0,jumps:[],dayOverlap:0,hourOverlap:0,dayDisjoint:0,hourDisjoint:0};
for(let w=0;w<7;w++){stats.A+=A[w]===S[m(12*w,28)];stats.P+=P[w]===S[m(12*w,28)];stats.B+=B[w]===S[m(12*w+12,28)];stats.X+=X[w]===S[m(12*w+10,28)];for(let month=1;month<=12;month++)stats.shift+=m((12*w+month+11)-(12*w+month-1),28)===12}
for(let n=0;n<420;n++){let u=Math.floor(n/60),w=m(n,7),a=m(10+12*w,28),b=m(10+12*(w+u),28);for(let h=0;h<12;h++){stats.hours+=m(a+h,28)===m(10+12*n+h,28);stats.cont+=a===b}if(n%60===59){let next=(n+1)%420,wn=m(next,7),un=Math.floor(next/60);stats.jumps.push([u+1,S[m(a+11,28)],S[m(10+12*wn,28)],S[m(b+11,28)],S[m(10+12*(wn+un),28)],m(10+12*(wn+un)-(b+11),28)])}}
for(let x=0;x<28;x++)for(let d of [1,-1]){stats.dayOverlap+=m(x+d,28)===m(x+d,28);stats.hourOverlap+=m(x+d,28)===m(x+d,28);stats.dayDisjoint+=m(x+4*d,28)===m(x+d,28);stats.hourDisjoint+=m(x+8*d,28)===m(x+d,28)}
const years=[1624,1683,1684,1842].map(Y=>{let H=m(Y+14,28),w=m(H-3,7);return [Y,S[H],S[m(12*w,28)],S[m(12*w+10,28)],S[m(12*w+12,28)],S[m(12*w+22,28)]]});
console.log(JSON.stringify({stats,years},null,2));
if(stats.A!==7||stats.P!==6||stats.B!==7||stats.X!==7||stats.shift!==84||stats.hours!==5040||stats.cont!==720||stats.dayDisjoint!==0||stats.hourDisjoint!==0||stats.jumps.some(j=>j[5]!==13))throw Error("GZ47 regression");