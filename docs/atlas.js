"use strict";
const node=(tag,value,cls)=>{const e=document.createElement(tag);if(value!==undefined)e.textContent=value;if(cls)e.className=cls;return e;};
function link(label,url){const a=node("a",label);a.href=url;return a;}
function card(title,tag,description){const a=node("article");a.append(node("p",tag,"tag"),node("h3",title),node("p",description));return a;}
function details(a,title,items){a.append(node("h3",title));const ul=node("ul");for(const item of items)ul.append(node("li",item));a.append(ul);}
async function read(name){const r=await fetch("data/"+name+".json");if(!r.ok)throw Error(name+" unavailable");return r.json();}
async function foundations(){
 const [s,c]=await Promise.all([read("sources"),read("connections")]);
 const grid=document.querySelector("#source-cards"),search=document.querySelector("#search");
 function render(){
  grid.replaceChildren();const q=search.value.toLowerCase();
  const filtered=s.sources.filter(x=>[x.repository,x.domain,x.scope].join(" ").toLowerCase().includes(q));
  for(const x of filtered){const a=card(x.repository,x.domain,x.scope);a.append(node("p","Revision: "+x.revision.slice(0,12),"muted"),node("p","License metadata: "+x.repository_license+(x.archived?" / Archived":""),"muted"),link("View pinned source",x.url+"/tree/"+x.revision));grid.append(a);}
  if(!filtered.length)grid.append(node("p","No matching source."));
 }
 render();search.addEventListener("input",render);
 for(const x of s.reference_resources){const a=card(x.id,"Reference resource",x.scope);a.append(link("Visit source",x.url));document.querySelector("#references").append(a);}
 for(const x of c.connections){const a=card(x.title,"Finite calculation example",x.statement);details(a,"Mapping",Object.entries(x.mapping).map(([k,v])=>k+": "+v));details(a,"Assumptions",x.premises);details(a,"Preserved properties",x.invariants);details(a,"Limits",x.non_transfer);a.append(node("p","Example: "+Object.entries(x.evidence.expected).map(([k,v])=>k+" = "+(Array.isArray(v)?v.join(", "):v)).join("; ")),node("p",x.evidence.scope,"muted"),link("Reproduce the calculation","https://github.com/Footloose9/scientia-universalis/blob/main/"+x.evidence.script));a.id="connection-"+x.id;if(x.evidence.derivation){a.append(node("p","Derivation and limits","muted"),link("Read derivation","https://github.com/Footloose9/scientia-universalis/blob/main/"+x.evidence.derivation));}if(x.depends_on){const ul=node("ul");for(const id of x.depends_on){const prior=c.connections.find(v=>v.id===id);const li=node("li");li.append(link(prior?prior.title:id,"#connection-"+id));ul.append(li);}a.append(node("h3","Supporting connections"),ul);}document.querySelector("#connection-cards").append(a);}
}
async function landscape(){
 const d=await read("landscape"),grid=document.querySelector("#landscape-cards");
 for(const g of d.domains){const a=card(g.title,"Discovery group","Topics in the initial landscape");details(a,"Topics",g.topics);grid.append(a);}
 const a=card("Classification references","External standards",d.scope);for(const x of d.references){a.append(node("p",x.rights,"muted"),link(x.name,x.url));}grid.append(a);
}
async function research(){
 const [d,h]=await Promise.all([read("openai-math"),read("openai-math-history")]);
 const base=d.repository+"/blob/"+d.revision+"/";
 const grid=document.querySelector("#research-cards"),search=document.querySelector("#research-search"),more=document.querySelector("#research-more");
 document.querySelector("#research-summary").textContent=d.family_count+" families / "+d.manuscript_count+" manuscripts / "+d.scope_document_count+" family scope documents. "+d.scope;
 let limit=24;
 function render(){
  const q=search.value.toLowerCase().trim(),matches=d.families.filter(f=>[f.id,f.title,...f.manuscripts.map(p=>p.title)].join(" ").toLowerCase().includes(q));
  grid.replaceChildren();grid.append(node("p",matches.length+" matching families","muted"));
  for(const f of matches.slice(0,limit)){
   const a=card(f.title,"Family "+f.id,"Publisher catalogue reference; no independent proof judgment.");
   a.append(link("Catalogue entry",base+"CONTENTS.md#L"+f.line));
   const ul=node("ul");for(const p of f.manuscripts){const li=node("li");li.append(link(p.title,base+p.path.split("/").map(encodeURIComponent).join("/")));ul.append(li);}a.append(ul);
   if(f.formalization_scope)a.append(link("Upstream formalization scope",base+f.formalization_scope.path));
   grid.append(a);
  }
  more.hidden=matches.length<=limit;
 }
 search.addEventListener("input",()=>{limit=24;render();});more.addEventListener("click",()=>{limit+=24;render();});render();
 for(const e of h.events){const a=card(e.kind,e.date,e.summary+" ("+e.count+")");if(e.titles)details(a,"Manuscripts",e.titles);a.append(link("Publisher notice",base+e.source));document.querySelector("#history-cards").append(a);}
}
function report(id,error){document.querySelector(id).append(node("p","Could not load this section. Use its JSON link.","muted"));console.error(error);}
foundations().catch(e=>report("#source-cards",e));landscape().catch(e=>report("#landscape-cards",e));research().catch(e=>report("#research-cards",e));
