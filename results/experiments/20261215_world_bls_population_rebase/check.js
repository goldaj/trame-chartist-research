// Node.js. BLS Employment Situation Table C (January 2020 and January 2021).
const x={
  2020:{pop:[-679,-811,132],labor:[50,-524,574],empl:[-89,-507,418],unempl:[139,-17,156],unemplRate:[.1,0,.1]},
  2021:{pop:[-379,-476,97],labor:[-406,-200,-206],empl:[201,-180,381],unempl:[-606,-20,-586],unemplRate:[-.4,0,-.4]},
};
for(const [year,d] of Object.entries(x)){
 const flipped=[];
 for(const [k,[a,b,c]] of Object.entries(d)){if(Math.abs(a-b-c)>1e-8)throw Error(k);
 if(Math.sign(a)!==Math.sign(c))flipped.push(k);}
 console.log(JSON.stringify({year,flipped,table:d}));
}
