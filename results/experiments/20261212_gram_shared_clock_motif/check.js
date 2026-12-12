const test=(a,b,c)=>b-a>=1&&b-a<=2&&c-b>=1&&c-b<=2;
const classify=(g,n)=>g===n?2:g>0?1:0;
const table=Array.from({length:3},()=>[0,0,0]);
let n=0,impossibleCase,certainCase;
for(let a=0;a<6;a++)for(let b=0;b<6;b++)for(let c=0;c<6;c++)
for(let x=0;x<=2;x++)for(let y=0;y<=2;y++){
 const lo=Math.max(1-b+a,c-b-2),hi=Math.min(2-b+a,c-b-1),k=x+y;
 const formula=(Math.max(lo,-k)>Math.min(hi,k))?0:(lo<=-k&&hi>=k)?2:1;
 let gs=0,ns=0,gi=0,ni=0;
 for(let u=-x;u<=x;u++)for(let v=-y;v<=y;v++){
    gs+=+test(a+u,b+v,c+u);ns++;
    for(let w=-x;w<=x;w++){gi+=+test(a+u,b+v,c+w);ni++;}
 }
 const C=classify(gs,ns),I=classify(gi,ni);
 if(formula!==C)throw Error("oracle mismatch");
 table[I][C]++;n++;
 if(I===1&&C===0)impossibleCase??=[a,b,c,x,y];
 if(I===1&&C===2)certainCase??=[a,b,c,x,y];
}
console.log(JSON.stringify({n,table,impossibleCase,certainCase}));
