// Exact static source-conditioned inequalities, no production calendar.
const abs=n=>n<0n?-n:n,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}if(!d)throw Error("zero");const g=gcd(n,d);return {n:n/g,d:d/g}}
const add=(a,b)=>F(a.n*b.d+b.n*a.d,a.d*b.d),sub=(a,b)=>F(a.n*b.d-b.n*a.d,a.d*b.d),mul=(a,b)=>F(a.n*b.n,a.d*b.d),div=(a,b)=>F(a.n*b.d,a.d*b.n),show=a=>({fraction:String(a.n)+"/"+String(a.d),value:Number(a.n)/Number(a.d)});
const widths=[230000,70000,110000,92572,160000,180000,95000,180000,127500,155000,110000,165000,5000,97500,305000,25000,132500,67500,177500,200000,185000,127500,97500,162500,57500,60000,182500,95000];
const names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split(" ");
const C=F(3652572,10000),Q=F(913109,10000),B=F(454743,10000),W=F(Math.max(...widths),10000),U=F(101),two=F(2),one=F(1),g=z=>div(mul(z,sub(U,z)),F(2000));
const sum=F(widths.reduce((a,b)=>a+b,0),10000),mid=div(add(Q,W),two);
const bounds=[F(1),F(5),F(15),W].map(m=>({m:show(m),lo:show(div(mul(m,sub(U,m)),U)),hi:show(div(mul(m,sub(U,m)),sub(U,W)))}));
const gap=sub(div(C,F(4)),Q);
const branches=[F(9,8),F(7,8)].map(k=>({k:show(k),minResidualAtMid:show(div(mul(mul(mul(k,sub(one,div(mid,Q))),sub(U,W)),sub(mid,W)),F(2000))),signedDistanceJump:show(mul(mul(two,k),g(B))),wrongQuadrantResidual:show(mul(mul(k,g(B)),div(gap,Q)))}));
const result={widths:names.map((name,i)=>({name,units10000:widths[i]})),sum:show(sum),sumMinusC:show(sub(sum,C)),maxWidth:show(W),maxWidthName:names[widths.indexOf(Math.max(...widths))],gB:show(g(B)),bounds,mid:show(mid),gap:show(gap),branches};
console.log(JSON.stringify(result,null,2));
