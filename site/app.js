const STORES=[["creality","Creality Cloud"],["makerworld","MakerWorld"],["printables","Printables"],["cults3d","Cults3D"],["thingiverse","Thingiverse"],["thangs","Thangs"],["myminifactory","MyMiniFactory"]];
const grid=document.getElementById("grid"),filters=document.getElementById("filters"),dlg=document.getElementById("viewer");
let models=[],cat="All";
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
const safeUrl=u=>/^https:\/\//.test(u||"")?u:null;
fetch("data/models.json").then(r=>r.json()).then(d=>{models=d;drawFilters();draw();openFromHash()});
function drawFilters(){const cats=["All",...new Set(models.map(m=>m.category))];
 filters.innerHTML=cats.map(c=>'<button class="'+(c===cat?"on":"")+'">'+esc(c)+"</button>").join("");
 [...filters.children].forEach((b,i)=>b.onclick=()=>{cat=cats[i];drawFilters();draw()})}
function draw(){grid.innerHTML="";models.filter(m=>cat==="All"||m.category===cat).forEach(m=>{
 const el=document.createElement("article");el.className="card";
 const thumb=m.poster?'<img loading="lazy" src="'+esc(m.poster)+'" alt="">':"۞";
 el.innerHTML='<div class="thumb">'+thumb+'</div><div class="info"><h3>'+esc(m.name)+'</h3><div class="meta">'+esc(m.location||m.category)+'</div><span class="badge">'+(m.model?"Ready to print":"In production")+"</span></div>";
 el.onclick=()=>{location.hash=m.id};grid.appendChild(el)})}
function open(m){document.getElementById("v-name").textContent=m.name;
 document.getElementById("v-meta").textContent=[m.location,m.date].filter(Boolean).join(" · ");
 document.getElementById("v-summary").textContent=m.summary||"";
 document.getElementById("v-fit").textContent=m.model?"Main file fits 180×180×180 mm beds (Bambu A1 mini and up). Large version included for 250 mm-class beds.":"This model is being generated and checked for printability.";
 const mv=document.getElementById("mv");if(m.model){mv.src=m.model;mv.style.display=""}else{mv.removeAttribute("src");mv.style.display="none"}
 document.getElementById("v-buy").innerHTML=STORES.map(([k,n])=>{const u=safeUrl(m.listings&&m.listings[k]);return u?'<a target="_blank" rel="noopener" href="'+esc(u)+'">'+n+"</a>":"<span>"+n+" · soon</span>"}).join("");
 if(!dlg.open)dlg.showModal()}
function openFromHash(){const m=models.find(x=>x.id===location.hash.slice(1));if(m)open(m);else if(dlg.open)dlg.close()}
addEventListener("hashchange",openFromHash);
dlg.querySelector(".close").onclick=()=>{history.replaceState(null,"",location.pathname);dlg.close()};
dlg.addEventListener("close",()=>{if(location.hash)history.replaceState(null,"",location.pathname)});