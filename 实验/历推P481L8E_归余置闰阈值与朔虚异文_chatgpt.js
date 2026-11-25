// Exact mean-lunation-index threshold diagnostic, not a claim of historical leap rule.
const U=3040n,S=1110343n,M=89973n,N=96961740n;
const annual=S-12n*M,threshold=M-annual;
const report={annual:Number(annual),threshold:Number(threshold),void:Number(30n*U-M),centralNumerator:String(S-360n*U),centralDenominator:12,monthDriftNumerator:String(S-12n*M),monthDriftDenominator:12,thresholds:{}};
for(let t of [56760n,56706n,56906n,59306n]){let g={n:127,leap:0,falsePos:0,falseNeg:0,examples:[]};for(let y=-3;y<=123;y++){let a=(N+BigInt(y))*S,r=a%M,truth=(a+S)/M-a/M===13n,pred=r>=t;if(truth!==(r>=threshold))throw Error("index");g.leap+=+pred;g.falsePos+=+(pred&&!truth);g.falseNeg+=+(!pred&&truth);if(pred!==truth)g.examples.push({year:y+724,r:Number(r),truth,pred});}report.thresholds[String(t)]=g;}
console.log(JSON.stringify(report,null,2));