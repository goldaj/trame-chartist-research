function run() {
 const naive=Date.parse('2018-11-17T00:00:00Z');
 const publication=Date.parse('2018-11-20T00:00:00Z');
 const guard=Date.parse('2018-11-21T00:00:00Z');
 const calc=t=>({H1:(t-naive)/3600000,J1:(t-naive)/86400000});
 return {naive_first_origin:'2018-11-17T00:00:00Z',before_release_calendar_day:calc(publication),before_conservative_guard:calc(guard)};
}

console.log(JSON.stringify(run(),null,2));
