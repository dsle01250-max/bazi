// GZ786 frozen GZ784 A; raw S612 literal pair transcription
function run(A){
 const checks=[],ck=(k,v)=>{if(!v)throw Error(k)},check=(k,v)=>{ck(k,v);checks.push(k)},mod=(x,n)=>(x%n+n)%n,p=x=>1+mod(x-1,9);
 // S612 electronic transcription, copied in six groups of 10, preserve explicit variants.
 const men="2345678912"+"2456789123"+"4567891235"+"5678912345"+"6789123456"+"7891234567";
 const women="1987654321"+"9876543211"+"8765432197"+"7654321987"+"6543219876"+"5432198765";
 const years=Array.from({length:60},(_,i)=>({age:i+1,y:978-i,m:+men[i],f:+women[i]}));
 check("60 literal year pairs",men.length===60&&women.length===60);
 const pred=y=>({m:p(4-(y-1444)),f:p(8+(y-1444))});
 const rows=years.map(x=>({...x,...{expected:pred(x.y)},matchM:x.m===pred(x.y).m,matchF:x.f===pred(x.y).f,yearStar:A[mod(x.age-1,9)]}));
 const mismatches=rows.filter(x=>!x.matchM||!x.matchF);
 check("S612 distinct age 11/20/30 variants",mismatches.map(x=>x.age).join()==="11,20,30");
 check("57 pairs 116 individual fields",rows.filter(x=>x.matchM&&x.matchF).length===57&&rows.reduce((n,x)=>n+Number(x.matchM)+Number(x.matchF),0)===116);
 const anchors=[{y:924,m:5,f:7,source:"S2404"},{y:982,m:7,f:5,source:"S1473+S11427B"},{y:986,m:3,f:9,source:"P3403"}].map(x=>({...x,expected:pred(x.y),modDiff:[mod(x.m-pred(x.y).m,9),mod(x.f-pred(x.y).f,9)],sumMod:mod(x.m+x.f,9)}));
 check("924 conflict but later two anchors fit",anchors.map(x=>x.modDiff.join()).join("|")==="3,6|0,0|0,0");
 check("same 924 birth year disagrees between two historical texts",rows.find(x=>x.y===924).m===2&&rows.find(x=>x.y===924).f===1);
 const starts=[{y:1324,m:7,f:5},{y:1384,m:1,f:2},{y:1444,m:4,f:8}];
 check("three epoch starts from Korean text agree globally",starts.every(x=>pred(x.y).m===x.m&&pred(x.y).f===x.f));
 const ex=[{y:1448,m:9},{y:1450,f:5},{y:1443,m:5,f:7},{y:1438,m:1},{y:1442,f:6}];
 check("Korean native examples all 6 raw palace fields",ex.every(x=>["m","f"].every(k=>x[k]==null||pred(x.y)[k]===x[k])));
 const states=Array.from({length:81},(_,i)=>{const birth=978-Math.floor(i/9),age=1+i%9;return {birth,age,m:pred(birth).m,star:A[age-1],annualNow:pred(birth+age-1).m}});
 const keys=(fields)=>new Set(states.map(x=>fields.map(k=>x[k]).join("/"))).size;
 check("independent birth palace and age star span 81 joint states",keys(["m","star"])===81&&keys(["annualNow"])===9&&keys(["annualNow","star"])===81);
 const heaven=["赤虚","游盛","飞柱","通光","云贾","温土","微精","太仓","太清"];
 const dec=Array.from({length:9},(_,i)=>({age:10*(i+1),heaven:heaven[i],res:p(10*(i+1)),star:A[i]}));
 check("decade anchors match modulo nine but do not choose all-age algorithm",dec.every((x,i)=>x.res===i+1));
 const tests=Array.from({length:90},(_,i)=>i+10).map(age=>({age,mod:p(age),decade:Math.floor(age/10)}));
 check("decade-only selector agrees at 18 of 90 age indices",tests.filter(x=>x.mod===x.decade).length===18);
 return {scope:"S612 via electronic transcription not manuscript image, preserve 3 discrepant rows. Korean 1444 native epoch extrapolated backward as hypothesis; not proof of historical use. Years are calendrical labels not Gregorian birth dates. 81 states constructed independently, not observations. Nine heaven decade anchor secondary citation, no complete rule recovered.",checks,men,women,rows,mismatches,anchors,starts,examples:ex,states,dec,tests};
}
console.log(JSON.stringify(run(["罗睺","土","水","金","日","火","计都","月","木"]),null,2));
