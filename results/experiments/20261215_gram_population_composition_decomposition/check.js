// Node.js. Grid in fifths; numerator differences in twenty-fifths.
const v=[1,2,3,4], states=v.flatMap(a=>v.flatMap(b=>v.map(w=>[a,b,w])));
const O={pairs:0,signOverrides:0,strictOpposites:0,simpsonUp:0,flatAggregateNonflatInternal:0};
for(const [a,b,w] of states)for(const [c,d,z] of states){
 const total=z*c+(5-z)*d-(w*a+(5-w)*b);
 const internal=w*(c-a)+(5-w)*(d-b);
 const mix=(z-w)*(c-d);
 if(total!==internal+mix)throw Error('identity');
 O.pairs++;
 O.signOverrides+=Math.sign(total)!==Math.sign(internal);
 O.strictOpposites+=total*internal<0;
 O.simpsonUp+=c>a&&d>b&&total<0;
 O.flatAggregateNonflatInternal+=total===0&&internal!==0;
}
console.log(JSON.stringify(O,null,2));
