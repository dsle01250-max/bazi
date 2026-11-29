const calc=()=>{
 const mod=x=>(x%12+12)%12;
 const B=[..."子丑寅卯辰巳午未申酉戌亥"];
 const T=(y,m,d,h,e)=>({ming:mod(m+e*(h-y)),shen:mod(d-e*(h-m))});
 const row=T(4,5,7,2,-1);
 const path=(anchor,label,dir,target)=>Array.from({length:mod(target-label)+1},(_,i)=>[B[mod(anchor+dir*i)],B[mod(label+i)]]);
 const rows=[];for(let y=0;y<12;y++)for(let m=0;m<12;m++)for(let h=0;h<12;h++)for(let e of [-1,1]){
 const q=T(y,m,0,h,e).ming; const zw=mod(m-h),zs=mod(m+h),zp=mod(5-m-h);
 rows.push({y,m,h,e,q,other:mod(y+e*(h-m)),zw,zs,zp});
 }
 const counts=Object.fromEntries(["zw","zs","zp","other"].map(k=>[k,rows.filter(v=>v.q===v[k]).length]));
 const rotations=Object.fromEntries(["zw","zs","zp"].map(k=>[k,[-1,1].flatMap(a=>Array.from({length:12},(_,c)=>rows.filter(v=>v.q===mod(a*v[k]+c)).length))]));
 const fu=["命","财","兄","田","子","奴","妻","疾","迁","官","福","相"],seven=["命","财","兄","田","子","奴","妻","疾","迁","官","福","相"],tai=["命","兄","妻","子","财","田","官","奴","疾","福","相","父"];
 const perm=(x,y)=>[-1,1].flatMap(a=>Array.from({length:12},(_,c)=>({a,c,matches:x.filter((v,i)=>v===y[mod(a*i+c)]).length})));
 return {example:{inputs:["戊辰","丁巳","辛未","庚寅"],ming:B[row.ming],shen:B[row.shen],mingPath:path(5,4,-1,2),shenPath:path(7,5,1,2)},gridSize:rows.length,counts,rotationMax:Object.fromEntries(Object.entries(rotations).map(([k,v])=>[k,Math.max(...v)])),rotationAll:rotations,yearFiberSizes:[-1,1].map(e=>new Set(Array.from({length:12},(_,y)=>T(y,5,7,2,e).ming)).size),fuSeven:perm(fu,seven),fuTai:perm(fu,tai),commonPalaces:fu.filter(v=>tai.includes(v)),fu,tai,seven};
};
console.log(JSON.stringify(calc(),null,2));
