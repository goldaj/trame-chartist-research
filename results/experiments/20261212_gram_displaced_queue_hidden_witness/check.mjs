let r={visible_traces:0,depth_worlds:0,ambiguous:0,can_reverse_naive:0,witness:null};
for(let q0=1;q0<=6;q0++)for(let q2=1;q2<=6;q2++){
  const net=new Set(),naive=Math.sign(q2-q0);
  const visible=[[10,q0],[11,1],[10,q2]];
  const deeper=[];
  for(let q1=0;q1<=6;q1++){
    const book=[[[10,q0]],[[11,1],...(q1?[[10,q1]]:[])],[[10,q2]]];
    if(JSON.stringify(visible)!==JSON.stringify(book.map(l=>l[0])))throw Error('fixture');
    r.depth_worlds++;net.add(Math.sign(q1-q0));deeper.push(q1);
  }
  r.visible_traces++;
  if(net.size>1)r.ambiguous++;
  if(naive&&net.has(-naive)){
    r.can_reverse_naive++;
    if(!r.witness&&net.has(1)&&net.has(-1))r.witness={visible,lower:q0-1,higher:q0+1,naive};
  }
}
if(!r.witness||r.ambiguous!==r.visible_traces)throw Error('witness');

console.log(JSON.stringify(r));
