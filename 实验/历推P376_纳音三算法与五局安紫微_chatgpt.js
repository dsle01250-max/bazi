const mod=(x,m)=>((x%m)+m)%m, stems=[..."甲乙丙丁戊己庚辛壬癸"],branches=[..."子丑寅卯辰巳午未申酉戌亥"];
const ref=[..."金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"];
const N=q=>"金火木水土"[Math.floor(mod(4*Math.floor(mod(q,30)/2),15)/3)];
const tx=q=>{let a=2*Math.floor(mod(q,60)/2),s=x=>9-mod(x,5),b=x=>9-mod(x,6);return "金木土火水"[mod(49-s(a)-b(a)-s(a+1)-b(a+1),5)]};
const six=q=>{let end=[6,7,4,5,2,3][mod(q,6)];let n=1+mod(end-mod(q,10),10);return ({7:"金",3:"火",9:"木",1:"土",5:"水"})[n]};
let checks=[0,0,0,0];for(let q=0;q<60;q++){let a=ref[Math.floor(q/2)];checks[0]+=N(q)===a;checks[1]+=tx(q)===a;checks[2]+=six(q)===a;checks[3]+=N(q)===N(q+30)}
const F=(y,b)=>mod(2*y+2+mod(b-2,12),10), crt=(s,b)=>Array.from({length:60},(_,q)=>q).find(q=>q%10===s&&q%12===b), bureau={水:2,木:3,金:4,土:5,火:6};
const B=(y,b)=>bureau[N(crt(F(y,b),b))], Z=(k,d)=>{let c=Math.ceil(d/k),r=c*k-d;return mod(1+c+(r%2?-r:r),12)};
const raw={2:{丑:[1,24,25],寅:[2,3,26,27],卯:[4,5,28,29],辰:[6,7,30],巳:[8,9],午:[10,11],未:[12,13],申:[14,15],酉:[16,17],戌:[18,19],亥:[20,21],子:[22,23]},3:{辰:[1,9,11],丑:[2,28],寅:[3,9],巳:[4,12,14],卯:[6,8],午:[7,15,17],未:[10,18,20],申:[13,21,23],酉:[16,24,26],戌:[19,27,29],亥:[22,30],子:[25]},4:{亥:[1],辰:[2,12,15,21],丑:[3,9],寅:[4,7,13],子:[5],巳:[6,16,19,25],卯:[8,11,17],午:[10,20,23,29],未:[14,24,27],申:[18,28],酉:[22],戌:[26]},5:{午:[1,13,25,29],亥:[2,26],辰:[3,15,19,27],丑:[4,12],寅:[5,9,17],未:[6,18,30],子:[7],巳:[8,20,24],卯:[10,14,22],申:[11,23],酉:[16,28],戌:[21]},6:{酉:[1,20],午:[2,16,30],亥:[3,13],辰:[4,18,23],丑:[5,15,25],寅:[6,11,21],戌:[7,26],未:[8,22],子:[9,19],巳:[10,24,29],卯:[12,17,27],申:[14,28]}};
let rows=[];for(let k=2;k<=6;k++){let seen=new Set(),n=0,ok=0,bad=[];for(let [b,ds] of Object.entries(raw[k]))for(let d of ds){n++;seen.add(d);if(Z(k,d)===branches.indexOf(b))ok++;else bad.push([d,b,branches[Z(k,d)]]);}rows.push({k,n,ok,bad,missing:Array.from({length:30},(_,i)=>i+1).filter(d=>!seen.has(d)),pattern:Array.from({length:30},(_,i)=>branches[Z(k,i+1)]).join("")})}
let byYear=[];let count=0,full=0,changed=0;let matrices=[];for(let y=0;y<10;y++){let r=[];for(let b=0;b<12;b++){r.push(B(y,b));if(B(y,b)!==B(mod(y+5,10),b))throw Error("paired");}matrices.push(r);byYear.push(r.reduce((a,k)=>(a[k]=(a[k]||0)+1,a),{}));}
for(let q=0;q<60;q++)for(let b=0;b<12;b++){count++;full+=B(q%10,b)===bureau[N(q)];}
let hRows=[];for(let h=0;h<12;h++){let b0=mod(7-h,12),b1=mod(8-h,12),k0=B(3,b0),k1=B(3,b1),n=0;for(let d=1;d<=29;d++)n+=Z(k0,d)!==Z(k1,d);hRows.push({h:branches[h],b0:branches[b0],b1:branches[b1],k0,k1,n});changed+=n;}
let half=0;for(let h=0;h<12;h++){let k0=B(3,mod(7-h,12)),k1=B(3,mod(8-h,12));for(let d=16;d<=29;d++)half+=Z(k0,d)!==Z(k1,d);}
let equiv=[];for(let k=2;k<=6;k++)for(let l=k+1;l<=6;l++){let n=0;for(let d=1;d<=30;d++)n+=Z(k,d)===Z(l,d);equiv.push([k,l,n]);}
console.log(JSON.stringify({checks,rows,byYear,matrices,count,full,hRows,changed,half,equiv,example:[B(0,2),branches[Z(B(0,2),1)]]},null,2));