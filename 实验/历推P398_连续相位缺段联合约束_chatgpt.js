// P398 second test: one continuous right-closed phase across each gap, no original edits.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'历推P393_罗计全表逐月差分_chatgpt.js'),'utf8');
const raw=id=>JSON.parse(src.match(new RegExp('const '+id+'=(.*);'))[1]);
function strict(R,K){
 const names=[..."奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁"],w=[17,13,15,11,16,1,9,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10],C=365,edges=w.map((_,i)=>w.slice(0,i).reduce((s,x)=>s+x,0));
 const mod=x=>(x%C+C)%C,dec=x=>{x=mod(x);let n=edges.findLastIndex(v=>v<=x);return names[n]+(x-edges[n]+1)};
 function parse(s){let n=-1,a=[];for(let line of s.split("\n")){let c=line.split(" "),bad=c.length!==12;if(bad)a.push(...Array(12).fill(null));for(let token of c){let [,h,d]=token.match(/^([^\d初]*)(初\d*|\d+)?$/)||[];if(h)n=names.indexOf(({风:"箕",昂:"昴"}[h]||h));let v=d==="初"||d==="初1"?1:/^\d+$/.test(d||"")?+d:null;if(!bad)a.push(n>=0&&v!==null&&v<=w[n]&&v>=1?mod(edges[n]+v-1):null);}}return a;}
 const out={};
 for(const [id,raw,sgn,v] of [["R",R,-1,1825/1116],["K",K,1,2555/743]]){
 let a=parse(raw),gaps=[];
 for(let i=0;i<a.length;i++){if(a[i]!==null)continue;let l=i-1,h=i;while(h<a.length&&a[h]===null)h++;if(l<0||h>=a.length)throw Error("boundary");let q=a[l],expected=q+sgn*v*(h-l),right=a[h]+C*Math.round((expected-a[h])/C),lo=Math.max(0,right-expected),hi=Math.min(1,right+1-expected);
 let phases=[];if(hi-lo>1e-9){let cuts=[lo,hi];for(let j=l+1;j<h;j++){let p=q+sgn*v*(j-l);for(let k=Math.floor(p+lo);k<=Math.ceil(p+hi);k++){let x=k-p;if(x>lo+1e-9&&x<hi-1e-9)cuts.push(x);}}cuts.sort((a,b)=>a-b);for(let x=1;x<cuts.length;x++){let u=(cuts[x-1]+cuts[x])/2;phases.push(Array.from({length:h-l-1},(_,j)=>dec(Math.ceil(q+u+sgn*v*(j+1)-1e-9)-1)));}}
 gaps.push({start:i+1,end:h,left:dec(q),right:dec(a[h]),phase:[lo,hi],paths:phases});i=h-1;
 }
 out[id]=gaps;
 }
 return out;
}
console.log(JSON.stringify(strict(raw('R'),raw('K')),null,2));
