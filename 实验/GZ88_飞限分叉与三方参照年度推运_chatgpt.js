function run(){
 const mod=(x,n)=>(x%n+n)%n, names="命財兄田男奴妻疾遊官福貌",order=[0,11,10,9,8,7,6,5,4,3,2,1],raw=["命命妻妻男遊命命妻妻男遊命命妻","貌貌奴奴田疾貌貌奴奴","福福男男妻兄福福男男妻","官官田田財奴官官田田財奴官官田","遊遊兄兄男命遊遊","疾疾財財田貌疾","妻妻命命福兄妻妻命命福","奴奴貌貌財","男男福福","田田官官疾","兄兄遊遊福","財財疾疾"];
 const offset=(j,s,kind)=>kind==="six"?[0,0,6,6,4*s,-4*s][j%6]:j<4?[0,0,6,6][j]:[4*s,-4*s,0][(j-4)%3];
 const fits={};for(const kind of ["six","threeAfterFour"]){const rows=order.map((i,k)=>{const n=[1,-1].map(s=>[...raw[k]].filter((z,j)=>z===names[mod(i+offset(j,s,kind),12)]).length);return {i,n}});fits[kind]={fixedPlus:rows.reduce((a,r)=>a+r.n[0],0),fixedMinus:rows.reduce((a,r)=>a+r.n[1],0),perHouseMax:rows.reduce((a,r)=>a+Math.max(...r.n),0),parityMax:Math.max(...[0,1].map(p=>rows.reduce((a,r)=>a+r.n[(r.i+p)%2],0)))}}
 const tr=[["土水木","水土木"],["金月火","月金火"],["日木土","木日土"],["金火月","火金月"]];let same=0,first=0,N=0;for(let C=0;C<12;C++)for(let S=0;S<12;S++)for(let a=0;a<2;a++){let x=tr[C%4][a],y=tr[S%4][a];N++;same+=+(x===y);first+=+(x[0]===y[0]);}
 let annual={n:0,same:0,noReflection:0};for(let C=0;C<12;C++)for(let age=1;age<=12;age++){let z=mod(10-C,12),p=mod(z+age-1,12),c=mod(C-age+1,12);annual.n++;annual.same+=+(mod(10-p,12)===c);annual.noReflection+=+(mod(C+age-1,12)===c)}
 const H=(y,b)=>mod(2*y+2+mod(b-2,12),10);let stem={n:0,agree:0,legal:0,repeat12:0,repeat60:0};for(let y=0;y<10;y++)for(let b=0;b<12;b++)for(let d of [-1,1]){let m=H(y,b);stem.repeat12+=+(mod(m+d*12,10)===m);stem.repeat60+=+(mod(m+d*60,10)===m);for(let k=0;k<12;k++){let B=mod(b+d*k,12),q=mod(m+d*k,10),p=H(y,B);stem.n++;stem.agree+=+(p===q);stem.legal+=+(q%2===B%2)}}
 const degree=Array.from({length:9},(_,i)=>({d:i+2,a:11+Math.floor(i/3)}));
 return {fits,triplicity:{N,same,first},annual,stem,degree,baziExample:{days:5+3/12,years:(5+3/12)/3,nominalDays:(5+3/12)*120}};
}
console.log(JSON.stringify(run(),null,2));
