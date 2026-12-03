// Synthetic transfer of common-boundary topology, NOT historical Song algorithm.
const W=[230000,70000,110000,92572,160000,180000,95000,180000,127500,155000,110000,165000,5000,97500,305000,25000,132500,67500,177500,200000,185000,127500,97500,162500,57500,60000,182500,95000].map(BigInt),names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split(" ");
const I=909486n,h=14628n,B=454743n,U=10000n,den=2000n*U*U,abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const show=(n,d=den)=>{let g=gcd(n,d);return {fraction:String(n/g)+"/"+String(d/g),value:Number(n)/Number(d)}};
const g=m=>m*(101n*U-m),base=(I-h)*den/U;
const A=(m,k=1n)=>base+k*(g(m)-g(m+h));
const rows=W.map((w,i)=>{if(w+h>=B)throw Error("fold");const left=A(w),right=A(0n),jump=right-left;if(jump!==-2n*h*w)throw Error("identity");return {name:names[i],w:show(w,U),from:show(right),to:show(left),jump:show(jump),oldNear:show(A(w)-base)}});
const max=rows.reduce((a,b)=>Math.abs(a.jump.value)>Math.abs(b.jump.value)?a:b);
const result={base:show(base),K1:{min:show(A(0n)),max:show(A(305000n)),maxJump:max,rows},K9_8:{maxJump:show(-2n*h*305000n*9n,den*8n)},Kminus7_8:{maxJump:show(2n*h*305000n*7n,den*8n)},sumJumps:show(W.reduce((n,w)=>n-2n*h*w,0n))};
console.log(JSON.stringify(result,null,2));
