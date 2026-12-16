const fixture=[
{day:"fiction-1",contract:"J",gc:180000,spread:600},
{day:"fiction-2",contract:"J",gc:181500,spread:600},
{day:"fiction-3",contract:"J",gc:181500,spread:400},
{day:"fiction-4",contract:"M",gc:183000,spread:1900}
];
const check=()=>{
 let out=fixture.map(i=>({...i,gsp:i.gc-i.spread}));
 if(out.some(i=>i.gc-i.gsp!==i.spread))throw Error("spread");
 let steps=out.slice(1).map((b,j)=>{
 const a=out[j];return {dGC:b.gc-a.gc,dGSP:b.gsp-a.gsp,dSpread:b.spread-a.spread,roll:a.contract!==b.contract};
 });
 if(steps.some(i=>i.dGSP!==i.dGC-i.dSpread)||steps[0].dGC!==steps[0].dGSP||steps[2].dGSP!==0||!steps[2].roll)throw Error("identity");
 return {units:"cents fictifs par once",steps};
}
console.log(JSON.stringify(check(),null,2));
