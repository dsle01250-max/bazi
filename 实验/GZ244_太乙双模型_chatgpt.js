const mod=x=>(x%12+12)%12;
const A=(y,m,d,h,e)=>[mod(m+e*(h-y)),mod(d-e*(h-m))], B=(y,m,d,h,e)=>[mod(y+e*(h-m)),mod(y+e*(d-m))];
const examples=[["GZ243",4,5,7,2,-1,7,4],["识典甲",0,2,4,8,1,6,2],["识典乙",1,2,0,8,-1,7,3],["NCL乙（丙午）",1,2,6,8,-1,7,9]];
let counts={N:0,m:0,b:0,both:0,byDir:{"1":[0,0,0,0],"-1":[0,0,0,0]}};for(let y=0;y<12;y++)for(let m=0;m<12;m++)for(let d=0;d<12;d++)for(let h=0;h<12;h++)for(const e of [-1,1]){let a=A(y,m,d,h,e),b=B(y,m,d,h,e),u=+(a[0]===b[0]),v=+(a[1]===b[1]);counts.N++;counts.m+=u;counts.b+=v;counts.both+=u*v;let c=counts.byDir[e];c[0]++;c[1]+=u;c[2]+=v;c[3]+=u*v}
console.log(JSON.stringify({examples:examples.map(([n,y,m,d,h,e,M,S])=>({n,actual:[M,S],A:A(y,m,d,h,e),B:B(y,m,d,h,e)})),counts},null,2));