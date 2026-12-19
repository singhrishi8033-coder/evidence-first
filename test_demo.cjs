// Exercise the bundled script with a minimal DOM stub. This does not test CSS or rendering.
const fs = require('node:fs'), path=require('node:path'), vm=require('node:vm');
const assert=require('node:assert/strict');
const source=fs.readFileSync(path.join(__dirname,'Evidence-First.html'),'utf8').split('<script>')[1].split('</script>')[0];
const nodes={};
const node=()=>({
  classList:{toggle(){}},focus(){},scrollIntoView(){},setAttribute(){},
  set innerHTML(value){
    this.html=value;this.children=[];this.options=[];
    for(const match of value.matchAll(/<button([^>]*)>(.*?)<\/button>/gs)){
      let el=node(); el.label=match[2];el.disabled=match[1].includes('disabled');
      this.children.push(el);
      if(match[1].includes('choice'))this.options.push(el);
      let id=match[1].match(/id="([^"]+)"/); if(id)nodes[id[1]]=el;
    }
  },
  querySelectorAll(q){assert.equal(q,'.choice');return this.options;}
});
for(let id of ['log','tabs','decision','tracker','title','reset'])nodes[id]=node();
const document={getElementById:id=>nodes[id],querySelector:q=>{assert.equal(q,'.new');return node()}};
const ctx=vm.createContext({document});vm.runInContext(source,ctx);
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'cases.json'),'utf8'));
assert.deepEqual(JSON.parse(vm.runInContext('JSON.stringify(cases)',ctx)), data);
function choose(i){
 assert(nodes.submit.disabled);
 nodes.decision.options[i].onclick();
 assert.equal(nodes.submit.disabled,false);
 nodes.submit.onclick();
}
for(let [index,c] of data.entries()){
 nodes.tabs.children[index].onclick();
 for(let first=0;first<3;first++) for(let last=0;last<3;last++){
   nodes.reset.onclick();
   assert(!nodes.log.html.includes(c.events[3][2]));
   choose(first);
   assert(nodes.log.html.includes(c.events[3][2]));
   assert(nodes.decision.html.includes(c.options[first]));
   choose(last);
   assert(nodes.decision.html.includes(c.final[last]));
   assert(nodes.decision.html.includes(c.reason));
   assert.equal(nodes.decision.html.includes('fits the evidence'),last===c.answer);
 }
}
assert(nodes.tracker.html.includes('3 of 3'));
nodes.next.onclick();assert(nodes.log.html.includes(data[0].title));
nodes.reset.onclick();assert(nodes.tracker.html.includes('2 of 3'));
console.log('Passed: data parity, 27 decision paths, case navigation and restart.');
