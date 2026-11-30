function run(){
 const mod=(x,m)=>(x%m+m)%m,N=x=>mod(x-1,9)+1,star=["罗睺","土星","水星","金星","太阳","火星","计都","太阴","木星"],name=n=>"甲乙丙丁戊己庚辛壬癸"[mod(n,10)]+"子丑寅卯辰巳午未申酉戌亥"[mod(n,12)];
 const raw=[[1,10,19,28,37,46,55,64,73,82,91],[2,11,20,29,38,47,56,65,74,null,92],[3,12,21,30,39,48,57,66,75,84,93],[4,13,22,31,40,49,58,67,76,85,94]];
 const ages=raw.flatMap((seq,i)=>seq.map((a,j)=>({i:i+1,a,expected:i+1+9*j,match:a===null?null:N(a)===i+1})));
 const palace=[4,9,2,3,5,7,8,1,6],lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]].map(l=>l.reduce((s,i)=>s+palace[i],0));
 const branches=["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"],generals=["神后","大吉","功曹","太冲","天罡","太一","胜先","小吉","传送","从魁","河魁","登明"];
 const small=(a,m)=>(m?2:8)+(m?1:-1)*(a-1);
 const example=[["男",10,"丙子"],["男",21,"丙戌"],["男",22,"丁亥"],["男",23,"戊子"],["女",11,"壬戌"],["女",22,"辛亥"],["女",23,"庚戌"]].map(([sex,a,source])=>({sex,a,source,computed:name(small(a,sex==="男")),match:source===name(small(a,sex==="男"))}));
 const taboo=branches.map((b,i)=>({b,g:generals[i],months:[mod(i-2,6)+1,mod(i-2,6)+7]}));
 const fixedYear=Array.from({length:180},(_,i)=>({a:i+1,y:978-i,star:N(i+1),M:N(i+2),F:N(1-i),smallM:mod(small(i+1,true),12),smallF:mod(small(i+1,false),12),gzM:mod(small(i+1,true),60)}));
 const uniq=fn=>new Set(fixedYear.map(fn)).size;
 return {ages,clear:ages.filter(x=>x.a!==null).length,match:ages.filter(x=>x.match).length,ambiguous:ages.filter(x=>x.a===null),star,lines,taboo,example,external64:{a:64,star:star[N(64)-1]},external54:{a:54,star:star[N(54)-1]},periods:{ninePlusBirth9:uniq(x=>`${x.star},${x.M},${x.F}`),ninePlusBranch12:uniq(x=>`${x.star},${x.smallM}`),ninePlusSexagenary60:uniq(x=>`${x.star},${x.gzM}`)},fixedYearMapping:fixedYear.slice(0,9)};
}
console.log(JSON.stringify(run(),null,2));
