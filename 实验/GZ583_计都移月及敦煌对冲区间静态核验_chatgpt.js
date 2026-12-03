// Static table indexing and published longitude interval arithmetic only.
const row=["牛5","女0","女4","女8","女11","虚3","虚7","虚10","危4","危7","危10","危14"];
const shifts=[-2,0,2].flatMap(s=>[8,9].map(m=>({shift:s,month:m,sourceMonth:m+s,entry:row[m+s-1],sameMansion:row[m+s-1].startsWith("牛")})));
const R=[7856,10903],K=28929,calc={ascending:28534,descending:10534},opposite=K-18000,clamp=Math.max(R[0],Math.min(R[1],opposite));
const result={yearSpans:[868-806,930-868,930-806],firstRow:row,statedCycleJanuary:["牛5","女0","女4"],advanceSourceMonths:[1,2,3],conditionalMonthControls:shifts,opposition:{R:R.map(x=>x/100),K:K/100,opposite:opposite/100,minRelaxation:(opposite-clamp)/100,computedDescendingInside:calc.descending>=R[0]&&calc.descending<=R[1],computedAscendingResidual:(K-calc.ascending)/100},rateResidualDegrees:{annual62:(407*62-25200)/10,monthly62:(34*12*62-25200)/10,day36525_62:(36525*62-252000*9)/900}};
console.log(JSON.stringify(result,null,2));
