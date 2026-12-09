import {readFileSync} from 'node:fs';
function run(old){
 const w=old.weights, day=old.models.day.original, worldOrder=["Sun","Moon","North","Jupiter","Mercury","Saturn","South","Mars","Venus"], n=day.at(-1).end, units=old.unitsPerYear;let x=0;const world=worldOrder.map(p=>{let start=x;x+=w[p]*units;return {p,start,end:x}});
 const mod=(a,b)=>(a%b+b)%b;const pairs={};let same=0;for(let i=0;i<n;i++){let a=day.find(z=>z.start<=i&&i<z.end).p,b=world.find(z=>z.start<=i&&i<z.end).p;same+=+(a===b);pairs[a+"/"+b]=(pairs[a+"/"+b]||0)+1}
 const labels=Object.keys(w),planets=labels.filter(p=>p!=="North"&&p!=="South");const state=[];for(const e of labels)for(const p of labels)for(const g of planets.includes(p)?planets:[null])state.push({e,p,g,priority:e,partnerPresent:g!==null});
 const stat=keys=>{const m=new Map();for(const z of state){const k=JSON.stringify(keys.map(q=>z[q]));m.set(k,(m.get(k)||0)+1)}const hist={};for(const v of m.values())hist[v]=(hist[v]||0)+1;return {keys,distinct:m.size,hist}};
 const projection=[stat(["e"]),stat(["e","p"]),stat(["e","g"]),stat(["e","p","g"])];
 const anchor=Array.from({length:49},(_,i)=>{let a=Math.floor(i/7),h=i%7;return {a,h,offset:mod(h-a,7),matches:Array.from({length:7},(_,y)=>mod(a+y,7)===mod(h+y,7)).filter(Boolean).length}});
 const checks={sameTotal:x===n&&n===13125,worldOrder:world.map(z=>z.p).join()===worldOrder.join(),nonIdentical:same<n,conserve:Object.values(pairs).reduce((a,b)=>a+b,0)===n,states:state.length===459,priorityLoss:projection[0].distinct===9,mainStillLoss:projection[1].distinct===81,allRoles:projection[3].distinct===459,nodeException:state.filter(z=>!z.partnerPresent).length===18,anchorSeven:anchor.filter(z=>z.matches===7).length===7,anchorZero:anchor.filter(z=>z.matches===0).length===42};if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {checks,world,day,same,different:n-same,pairs,projection,anchor};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(new URL("../原始证据/GZ1043_九曜时权删节点与周期缩放及连续中限分层实际输出_chatgpt.json",import.meta.url),'utf8'))),null,2));
