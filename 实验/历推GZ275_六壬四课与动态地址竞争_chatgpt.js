function experiment(){
const R=[2,4,5,7,5,7,8,10,11,1],P=[2,11,3,10,1,0,4,9,5,8],m=x=>(x%12+12)%12;
const q=(r,b,d)=>[m(r+d),m(r+2*d),m(b+d),m(b+2*d)];
let shape={},geo=new Map,typed=new Set,amb={},eq=0,inv=0,sub1=0,sub2=0,free1=0,free2=0,match=[0,0,0,0];
for(let i=0;i<60;i++)for(let g=0;g<12;g++)for(let h=0;h<12;h++){
let s=i%10,b=i%12,d=m(g-h),r=R[s],v=q(r,b,d),p=q(P[s],b,d),k=v.join(","),f=q(P[s],b,m(d+r-P[s]));
geo.set(k,(geo.get(k)||0)+1);typed.add([s,...v].join(","));let n=new Set(v).size;shape[n]=(shape[n]||0)+1;eq+=+(r===b);inv+=+(m(v[1]-v[0])===d&&m(v[3]-v[2])===d&&m(2*v[0]-v[1])===r&&m(2*v[2]-v[3])===b);sub1+=+(v[0]===p[0]);sub2+=+(v[0]===p[0]&&v[1]===p[1]);free1+=+(v[0]===f[0]);free2+=+(v[0]===f[0]&&v[1]===f[1]);v.forEach((x,z)=>{if(x===m(d+3))match[z]++});
}
for(const v of geo.values())amb[v]=(amb[v]||0)+1;
const historical=q(R[8],10,m(11-2)),song=q(R[0],4,m(11-2)),bridge=q(R[3],11,m(1-6));
const F=(y,b)=>(2*y+2+m(b-2))%10,H=(s,b)=>(2*s+b)%10;
const up=[6,1,8],down=[11,6,1],outer=up.map(b=>F(7,b)),inner=down.map(b=>H(3,b));
let result={shape,eq,inv,geo:geo.size,typed:typed.size,amb,sub1,sub2,free1,free2,match,historical,song,bridge,outer,inner};
if(inv!==8640||geo.size!==576||typed.size!==720||free1!==8640||free2!==864||historical.join()!=="8,5,7,4"||song.join()!=="11,8,1,10"||bridge.join()!=="2,9,6,1"||outer.join()!=="0,7,2"||inner.join()!=="7,2,7")throw Error(JSON.stringify(result));return result;
}
console.log(JSON.stringify(experiment(),null,2));
