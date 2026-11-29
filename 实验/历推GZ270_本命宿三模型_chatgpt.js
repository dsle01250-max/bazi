function experiment(){
 const mod=(a,n)=>((a%n)+n)%n;
 const h27="婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕 斗 女 虛 危 室 壁 奎".split(" ");
 const h28="角 亢 氐 房 心 尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫".split(" ");
 const full="翼 角 氐 心 箕 女 室 婁 昴 觜 鬼 星".split(" ");
 const table=(m,d)=>h27[mod(h27.indexOf(full[m-1])+d-15,27)];
 function j(y,m,d){let a=Math.floor((14-m)/12);return d+Math.floor((153*(m+12*a-3)+2)/5)+365*(y+4800-a)+Math.floor((y+4800-a)/4)-32083}
 const rows=[[926,7,14,6,2],[1113,1,14,12,25],[1113,1,15,12,25]].map(([y,m,d,lm,ld])=>{let J=j(y,m,d);return{y,m,d,J,g:mod(J+49,60),w:mod(J+1,7),continuous28:h28[mod(J+11,28)],monthDay27:table(lm,ld)}});
 let n=0;for(let m=1;m<=12;m++)for(let d=1;d<=30;d++){if(table(m,d)!==h27[mod(h27.indexOf(full[m-1])+mod(d+12,27),27)])throw Error("formula");n++}
 if(rows[0].g!==23||rows[0].monthDay27!=="柳"||rows[1].monthDay27!=="箕"||rows[0].continuous28!=="亢"||rows[1].g!==44||rows[2].w!==3||n!==360)throw Error("regression");
 return {rows,formulaChecks:n};
}
console.log(JSON.stringify(experiment(),null,2));
