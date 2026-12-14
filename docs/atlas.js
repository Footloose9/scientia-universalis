"use strict";
const node=(tag,value,cls)=>{const e=document.createElement(tag);if(value!==undefined)e.textContent=value;if(cls)e.className=cls;return e;};
function link(label,url){const a=node("a",label);a.href=url;return a;}
function card(title,tag,description){const a=node("article");a.append(node("p",tag,"tag"),node("h3",title),node("p",description));return a;}
function details(a,title,items){a.append(node("h3",title));const ul=node("ul");for(const item of items)ul.append(node("li",item));a.append(ul);}
async function load(){
 const [sr,cr]=await Promise.all([fetch("data/sources.json"),fetch("data/connections.json")]);
 if(!sr.ok||!cr.ok)throw Error("Catalogue unavailable");
 const s=await sr.json(),c=await cr.json(),grid=document.querySelector("#source-cards"),search=document.querySelector("#search");
 function render(){
  grid.replaceChildren();const q=search.value.toLowerCase();
  const filtered=s.sources.filter(x=>[x.repository,x.domain,x.scope].join(" ").toLowerCase().includes(q));
  for(const x of filtered){const a=card(x.repository,x.domain,x.scope);a.append(node("p","Revision: "+x.revision.slice(0,12),"muted"),node("p","License metadata: "+x.repository_license+(x.archived?" / Archived":""),"muted"),link("View pinned source",x.url+"/tree/"+x.revision));grid.append(a);}
  if(!filtered.length)grid.append(node("p","No matching source."));
 }
 render();search.addEventListener("input",render);
 for(const x of s.reference_resources){const a=card(x.id,"Reference resource",x.scope);a.append(link("Visit source",x.url));document.querySelector("#references").append(a);}
 for(const x of c.connections){const a=card(x.title,"Finite calculation example",x.statement);details(a,"Mapping",Object.entries(x.mapping).map(([k,v])=>k+": "+v));details(a,"Assumptions",x.premises);details(a,"Preserved properties",x.invariants);details(a,"Limits",x.non_transfer);a.append(node("p","Example: flow = "+x.evidence.expected.flow+", middle potential = "+x.evidence.expected.middle),node("p",x.evidence.scope,"muted"),link("Reproduce the calculation","https://github.com/Footloose9/scientia-universalis/blob/main/"+x.evidence.script));document.querySelector("#connection-cards").append(a);}
}
load().catch(()=>document.querySelector("#source-cards").append(node("p","Could not load the catalogue. Use the JSON links.")));
