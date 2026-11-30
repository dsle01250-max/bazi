const later=["坎","艮","震","巽","离","坤","兑","乾"],early=["坤","震","离","兑","乾","巽","坎","艮"];
const same=later.map(x=>early.indexOf(x));const f=(p,j)=>[p,p+36,55-p,p+54,73-p,37-p,p+18,19-p][j],a=[1,8,3,4,9,2,7,6],w=x=>((x-1)%9+9)%9+1;
const rows=[];for(let s=0;s<8;s++)for(let r=0;r<3;r++)for(let u=0;u<3;u++){let k=w(a[s]+(s<4?1:-1)*(r-3*u));rows.push({s,k,p:s<4?k:10-k,geo:(s+5)%8,name:(same[s]+5)%8})}
console.log(JSON.stringify({same,variants:["geo","name"].flatMap(j=>["k","p"].map(p=>({j,p,unique:new Set(rows.map(x=>f(x[p],x[j]))).size,comp:rows.filter((x,i)=>{const y=rows[(i+36)%72];return f(x[p],x[j])+f(y[p],y[j])===73}).length})))},null,2));
