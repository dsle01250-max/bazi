// run with Node
function run(){const stars="火孛木金土月水炁計羅".split(""), stems="甲乙丙丁戊己庚辛壬癸".split("");
const raw=["火羅計炁水月土金木孛","孛火羅計炁水月土金木","木孛火羅計炁水月土金","金木孛火羅計炁水月土","木金木孛火羅計炁水月","月土金木孛火羅計炁水","水月土金木孛火羅計炁","炁水月土金木孛火羅計","計炁水月土金木孛火羅","羅計炁水月土金木孛火"];
const roles="禄暗福耗荫贵刑印囚权".split("");const mod=x=>(x%10+10)%10;function god(y,z){let e=(Math.floor(z/2)-Math.floor(y/2)+5)%5,p=y%2===z%2;return [["比肩","劫财"],["食神","伤官"],["偏财","正财"],["七杀","正官"],["偏印","正印"]][e][p?0:1]}
let res={forward:0,reverse:0,rows:[],mismatch:[],yang:roles.map((r,d)=>[r,god(0,d)]),yin:roles.map((r,d)=>[r,god(1,mod(1+d))]),closure:{sanchenWidths:3658550,sanchenStated:3652550,dachengWidths:3652550,dachengStated:3652050,unit:"1/10000古度"},inverse:0,parityInvariant:[],examples:[]};
for(let y=0;y<10;y++){let f=0,b=0;for(let d=0;d<10;d++){let a=raw[y][d];f+=+(a===stars[mod(y+d)]);b+=+(a===stars[mod(y-d)]);if(a!==stars[mod(y-d)])res.mismatch.push({stem:stems[y],col:d,raw:a,expect:stars[mod(y-d)]});let s=mod(y+d);res.inverse+=+(mod(s-y)===d&&mod(s-d)===y)}res.forward+=f;res.reverse+=b;res.rows.push({stem:stems[y],f,b})}for(let d=0;d<10;d++){const a=new Set(Array.from({length:10},(_,y)=>god(y,mod(y+d))));if(a.size===1)res.parityInvariant.push(roles[d])}res.examples=[{y:0,k:5,star:stars[mod(0+5)]},{y:1,k:2,star:stars[mod(1+2)]}];return res}
console.log(JSON.stringify(run(),null,2));
