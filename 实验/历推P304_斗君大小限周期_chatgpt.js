// P304; node this file. E1 formal labels, not historical samples.
const mod=x=>(x%12+12)%12;let n=0,eq=[0,0],total=[0,0],large=0;
for(let t=0;t<12;t++)for(let m=1;m<=12;m++)for(let h=0;h<12;h++){let M=mod(m+1-h),D=mod(t-(m-1)+h);if(mod(M+D-t)!==2)throw Error("D");n++;for(let delta of [-1,0,1])if(mod(M+mod(D-delta)-t)!==mod(2-delta))throw Error("leap")}
for(let b=0;b<12;b++)for(let a=1;a<=120;a++)for(let i=0;i<2;i++){let s=i===0?1:-1,X=mod(10-3*b+s*(a-1)),t=mod(b+a-1);total[i]++;if(X===t)eq[i]++}
for(let M=0;M<12;M++)for(let j=2;j<=6;j++)for(let s of [1,-1])for(let a=j;a<j+120;a++){let k=Math.floor((a-j)/10),A=mod(M+s*k),B=mod(M+s*(k+1));if(mod(B-A)!==mod(s)||mod(M+s*Math.floor((a+120-j)/10))!==A)throw Error("A");large++}
if(n!==1728||eq[0]!==0||eq[1]!==240||large!==14400)throw Error("counts");
console.log({doujun:n,small:total,small_equal:eq,large,leap:3*n});
