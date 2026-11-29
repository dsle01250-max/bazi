const calculate=()=>{
 const xs=[..."虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女"], ws=[..."日月火水木金土"];
 const rows=Array.from({length:420},(_,n)=>({n,g:n%60,x:n%28,w:n%7,b:n%12,s:n%10}));
 const cnt=(keys)=>new Set(rows.map(a=>keys.map(k=>a[k]).join(","))).size;
 const epochs=Array.from({length:7},(_,k)=>[xs[60*k%28],ws[60*k%7]]);
 const source=[..."虚奎毕鬼翼氐箕"];
 const reconstruct=rows.filter(({n,g,w})=>g+60*((2*(w-g)%7+7)%7)===n).length;
 const jd=[2180051,2219951,2376611,2418611];
 return {epochs,epochMatch:epochs.filter((a,i)=>a[0]===source[i]).length,counts:{gx:cnt(["g","x"]),gw:cnt(["g","w"]),bx:cnt(["b","x"]),sx:cnt(["s","x"]),xw:cnt(["x","w"])},reconstruct,compatible:rows.every(a=>a.g%4===a.x%4),jdnPhase:jd.map(j=>j%420),jdnDifferences:jd.slice(1).map((j,i)=>(j-jd[i])/420)};
};
console.log(JSON.stringify(calculate(),null,2));
