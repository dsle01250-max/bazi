// GZ17. Frozen A/R, electronic transcriptions, not emended.
const A="火孛木金土月水炁计罗",R="禄暗福耗荫贵刑印囚权";
const rows={火:"禄权囚印刑贵荫耗福暗",孛:"暗禄权囚印刑贵荫耗福",土:"荫耗福暗禄权囚印刑贵",水:"刑贵荫耗福暗禄权囚印",月:"贵印耗福暗禄权囚荫刑",炁:"荫刑贵印耗权暗禄福囚"};
const stems="甲乙丙丁戊己庚辛壬癸";let score={},errors=[];
for(const [star,row] of Object.entries(rows)){score[star]=0;for(let i=0;i<10;i++){const expected=R[(A.indexOf(star)-i+10)%10]; if(expected===row[i])score[star]++;else errors.push({star,stem:stems[i],expected,actual:row[i]});}}
const W="木金土月水炁?罗火孛";
const shifts=Array.from({length:10},(_,k)=>[k,[...W].filter((v,i)=>v!=="?"&&v===A[(i+k)%10]).length]);
const prison=["计","罗"].map((v,i)=>v===A[(i+8)%10]);
console.log(JSON.stringify({score,total:Object.values(score).reduce((a,b)=>a+b,0),errors,shifts,prison,predictedUnknown:A[(6+2)%10]},null,2));
