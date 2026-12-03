// Static fixed-season chart stress test, not production ephemeris.
const widths=[230000,70000,110000,92572,160000,180000,95000,180000,127500,155000,110000,165000,5000,97500,305000,25000,132500,67500,177500,200000,185000,127500,97500,162500,57500,60000,182500,95000];const names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split(" ");
const I=909486n,J=4n*I,B=I/2n,h=14628n,S=20000n,den=2000n*S*S,mod=(a,m)=>(a%m+m)%m,abs=a=>a<0n?-a:a,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const show=(n,d)=>{if(d<0n){n=-n;d=-d}let g=gcd(n,d);return {fraction:String(n/g)+"/"+String(d/g),value:Number(n)/Number(d)}};
function G(x){x=mod(x,2n*J);const r=x%(2n*I),z=r<=I?r:2n*I-r;return (x<4n*I?1n:-1n)*z*(101n*S-z)}
function V(x,w){return G(x+2n*w+2n*h)-G(x+2n*w)-G(x+2n*h)+G(x)}
let results=[];for(let wi=0;wi<widths.length;wi++){const w=BigInt(widths[wi]);let cuts=[0n,J];for(let j=0n;j<8n;j++)for(const o of [0n,h,w,w+h])cuts.push(mod(j*B-o,J));cuts=[...new Set(cuts)].sort((a,b)=>Number(a-b));let max={n:0n,d:1n,xn:0n,xd:1n},count=0;function take(n,d,xn,xd){if(d<0n){n=-n;d=-d}if(xd<0n){xn=-xn;xd=-xd}if(abs(n)*max.d>abs(max.n)*d)max={n,d,xn,xd}}for(let i=1;i<cuts.length;i++){let l=cuts[i-1],r=cuts[i],a=V(2n*l,w),z=V(2n*r,w),m=V(l+r,w),c2=2n*(z+a-2n*m),c1=z-a-c2;take(a,1n,l,1n);take(z,1n,r,1n);if(c2){let tn=-c1,td=2n*c2;if(td<0n){tn=-tn;td=-td}if(tn>0n&&tn<td){count++;take(4n*c2*a-c1*c1,4n*c2,l*td+(r-l)*tn,td)}}}results.push({name:names[wi],width:Number(w)/10000,peak:show(abs(max.n),max.d*den),phase:show(max.xn,max.xd*10000n),cuts:cuts.length,stationary:count})}
const result={period:show(J,10000n),shift:show(h,10000n),results,top:results.slice().sort((a,b)=>b.peak.value-a.peak.value).slice(0,3),min:Math.min(...results.map(r=>r.peak.value))};
console.log(JSON.stringify(result,null,2));
