/* Creative Hub Phase 1 front-end engine — all features run genuinely in the browser.
   Server-backed services (AI APIs, payments, realtime) show integration status. */
(function(){
"use strict";
var D = (typeof NEXORA_DATA!=="undefined") ? NEXORA_DATA : {};
var $=function(s,c){return (c||document).querySelector(s)};
var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
function lsGet(k,f){try{var v=localStorage.getItem("nx_"+k);return v?JSON.parse(v):f}catch(e){return f}}
function lsSet(k,v){try{localStorage.setItem("nx_"+k,JSON.stringify(v))}catch(e){}}
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
function toast(m){var t=$("#toast");if(!t){t=document.createElement("div");t.id="toast";t.className="toast";document.body.appendChild(t)}t.textContent=m;t.classList.add("show");setTimeout(function(){t.classList.remove("show")},3200)}
window.nxToast=toast;

/* Theme */
var theme=lsGet("theme","light");document.documentElement.setAttribute("data-theme",theme);
$$("[data-theme-toggle]").forEach(function(b){b.addEventListener("click",function(){theme=theme==="dark"?"light":"dark";document.documentElement.setAttribute("data-theme",theme);lsSet("theme",theme);toast(theme==="dark"?"Dark mode on":"Light mode on")})});

/* Drawer */
var drawer=$("#drawer");
$$("[data-drawer-open]").forEach(function(b){b.addEventListener("click",function(){if(drawer)drawer.classList.add("open")})});
$$("[data-drawer-close]").forEach(function(b){b.addEventListener("click",function(){if(drawer)drawer.classList.remove("open")})});

/* Reveal + counters */
if("IntersectionObserver" in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.12});$$(".reveal").forEach(function(el){io.observe(el)})}else{$$(".reveal").forEach(function(el){el.classList.add("in")})}
$$("[data-count]").forEach(function(el){var end=parseInt(el.getAttribute("data-count"),10)||0,suf=el.getAttribute("data-suffix")||"",st=null;function step(ts){if(!st)st=ts;var p=Math.min((ts-st)/1400,1);el.textContent=Math.round(end*p).toLocaleString()+suf;if(p<1)requestAnimationFrame(step)}requestAnimationFrame(step)});

/* Tabs */
$$("[data-tabs]").forEach(function(box){var tabs=$$(".tab",box),panels=$$(".panel",box);tabs.forEach(function(t,i){t.addEventListener("click",function(){tabs.forEach(function(x){x.classList.remove("on")});panels.forEach(function(x){x.classList.remove("on")});t.classList.add("on");if(panels[i])panels[i].classList.add("on")})})});

/* Generic chip filter: chips with data-filter, cards with data-cat inside [data-filter-scope] */
$$("[data-filter-scope]").forEach(function(scope){var chips=$$("[data-filter]",scope),cards=$$("[data-cat]",scope);chips.forEach(function(ch){ch.addEventListener("click",function(){chips.forEach(function(x){x.classList.remove("on")});ch.classList.add("on");var f=ch.getAttribute("data-filter");cards.forEach(function(c){c.style.display=(f==="All"||c.getAttribute("data-cat")===f||c.getAttribute("data-type")===f)?"":"none"})})})});

/* Live text search inside a scope: input[data-live-search] filters [data-search-item] */
$$("[data-live-search]").forEach(function(inp){var scope=inp.closest("[data-search-scope]")||document;inp.addEventListener("input",function(){var q=inp.value.toLowerCase();$$("[data-search-item]",scope).forEach(function(c){c.style.display=c.textContent.toLowerCase().indexOf(q)>-1?"":"none"})})});

/* Global smart search */
var pages=[["Home","index.html"],["About Us","about.html"],["Services","services.html"],["Portfolio","portfolio.html"],["AI Creative Studio","studio.html"],["PNG & Vector Library","library.html"],["Free Fonts","fonts.html"],["CV & Portfolio Builder","builders.html"],["AI Website Builder","builders.html#website"],["Design Marketplace","marketplace.html"],["Community","community.html"],["Earn & Grow","earn.html"],["Referral & Rewards","rewards.html"],["Blog & Tutorials","blog.html"],["Contact Us","contact.html"],["Login / Register","login.html"]];
var index=[];
pages.forEach(function(p){index.push({t:p[0],u:p[1],tag:"Page"})});
(D.services||[]).forEach(function(s){index.push({t:s.name,u:"services.html",tag:"Service"})});
(D.resources||[]).forEach(function(r){index.push({t:r.title,u:"library.html",tag:r.type})});
(D.fonts||[]).forEach(function(f){index.push({t:f.name+" font",u:"fonts.html",tag:"Font"})});
(D.posts||[]).forEach(function(p){index.push({t:p.title,u:"blog.html",tag:"Blog"})});
$$(".searchbar input").forEach(function(inp){var box=inp.parentElement.querySelector(".search-results");if(!box)return;inp.addEventListener("input",function(){var q=inp.value.trim().toLowerCase();if(q.length<2){box.classList.remove("open");return}var hits=index.filter(function(x){return x.t.toLowerCase().indexOf(q)>-1}).slice(0,7);box.innerHTML=hits.length?hits.map(function(h){return '<a href="'+h.u+'"><span>'+esc(h.t)+'</span><span class="tag">'+esc(h.tag)+'</span></a>'}).join(""):'<a href="library.html"><span>No match — browse the library</span><span class="tag">Search</span></a>';box.classList.add("open")});document.addEventListener("click",function(e){if(!inp.parentElement.contains(e.target))box.classList.remove("open")})});
var hs=$("#hero-search-form");if(hs){hs.addEventListener("submit",function(e){e.preventDefault();var q=$("#hero-q").value.trim();var hit=index.filter(function(x){return x.t.toLowerCase().indexOf(q.toLowerCase())>-1})[0];location.href=hit?hit.u:"library.html"})}

/* Site settings from admin (WhatsApp number, hero text) */
var settings=lsGet("settings",{whatsapp:"971582145708",waMsg:"Hello Creative Hub, I need design help."});
$$("[data-wa]").forEach(function(a){a.href="https://wa.me/"+settings.whatsapp+"?text="+encodeURIComponent(settings.waMsg||"Hello Creative Hub")});
var content=lsGet("content",{});
$$("[data-cnt]").forEach(function(el){var k=el.getAttribute("data-cnt");if(content[k])el.textContent=content[k]});

/* Forms -> local enquiries (visible in admin) */
$$("form[data-store]").forEach(function(f){f.addEventListener("submit",function(e){e.preventDefault();var key=f.getAttribute("data-store");var rec={at:new Date().toISOString()};$$("input,select,textarea",f).forEach(function(i){if(i.name)rec[i.name]=i.value});var arr=lsGet(key,[]);arr.unshift(rec);lsSet(key,arr);f.reset();toast(f.getAttribute("data-done")||"Saved. Thank you!")})});

/* Modal */
window.nxModal=function(html){var m=$("#modal");if(!m){m=document.createElement("div");m.id="modal";m.className="modal";m.innerHTML='<div class="modal-bg" onclick="nxCloseModal()"></div><div class="modal-box" id="modal-box"></div>';document.body.appendChild(m)}$("#modal-box").innerHTML=html;m.classList.add("open")};
window.nxCloseModal=function(){var m=$("#modal");if(m)m.classList.remove("open")};

/* Generated asset downloads (real SVG/PNG files created in the browser) */
function assetSVG(title,grad){var stops=grad.match(/#[0-9a-fA-F]{6}/g)||["#7047EB","#19C8D8"];return '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="'+stops[0]+'"/><stop offset="1" stop-color="'+(stops[1]||stops[0])+'"/></linearGradient></defs><rect width="1200" height="800" fill="url(#g)"/><circle cx="1020" cy="120" r="240" fill="rgba(255,255,255,.16)"/><circle cx="140" cy="700" r="180" fill="rgba(255,255,255,.12)"/><text x="600" y="400" font-family="Arial" font-size="54" font-weight="bold" fill="#fff" text-anchor="middle">'+esc(title)+'</text><text x="600" y="460" font-family="Arial" font-size="26" fill="rgba(255,255,255,.85)" text-anchor="middle">Creative Hub sample asset</text></svg>'}
function download(name,blob){var a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},800)}
$$("[data-dl-svg]").forEach(function(b){b.addEventListener("click",function(){var t=b.getAttribute("data-dl-svg"),g=b.getAttribute("data-grad")||"";download(t.replace(/[^a-z0-9]+/gi,"-")+".svg",new Blob([assetSVG(t,g)],{type:"image/svg+xml"}));var h=lsGet("downloads",[]);h.unshift({title:t,at:new Date().toISOString()});lsSet("downloads",h);toast("SVG downloaded")})});
$$("[data-dl-png]").forEach(function(b){b.addEventListener("click",function(){var t=b.getAttribute("data-dl-png"),g=b.getAttribute("data-grad")||"";var img=new Image();img.onload=function(){var c=document.createElement("canvas");c.width=1200;c.height=800;c.getContext("2d").drawImage(img,0,0,1200,800);c.toBlob(function(bl){download(t.replace(/[^a-z0-9]+/gi,"-")+".png",bl);toast("PNG downloaded")})};img.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(assetSVG(t,g))})});
$$("[data-fav]").forEach(function(b){b.addEventListener("click",function(){var f=lsGet("favs",[]);var t=b.getAttribute("data-fav");var i=f.indexOf(t);if(i>-1){f.splice(i,1);toast("Removed from favourites")}else{f.push(t);toast("Saved to favourites")}lsSet("favs",f)})});

/* Resource library catalog: 2,000 searchable Creative Hub sample assets */
(function(){
var grid=$("#lib-grid");if(!grid)return;
var CATS=[
["Business Objects","studio.jpg",["briefcase","growth chart","handshake","calendar","target","money bag","lightbulb","presentation board","office desk","calculator"]],
["Islamic Elements","library.jpg",["geometric ornament","mosque silhouette","crescent moon","arabesque pattern","lantern","calligraphy frame","dome arch","prayer beads","mandala pattern","tile pattern"]],
["Wedding Elements","library.jpg",["floral wreath","wedding rings","invitation frame","bouquet","monogram","dove pair","cake topper","lace border","rose corner","heart garland"]],
["Technology","web.jpg",["laptop mockup","smartphone","circuit board","robot","cloud server","headphones","smart watch","vr headset","drone","keyboard"]],
["Social Media Templates","social.jpg",["instagram post","story template","youtube thumbnail","facebook cover","reel cover","quote post","sale banner","profile frame","podcast cover","event post"]],
["Backgrounds","ai-art.jpg",["gradient mesh","abstract waves","neon glow","watercolor texture","geometric shapes","bokeh lights","marble texture","smoke effect","particle field","aurora sky"]],
["Furniture","print.jpg",["sofa","armchair","floor lamp","coffee table","wardrobe","bookshelf","dining set","bed frame","desk","mirror"]],
["Logo Templates","logo.jpg",["monogram","badge emblem","minimal mark","vintage emblem","letter logo","crown logo","leaf logo","shield logo","hexagon logo","script logo"]],
["Nature","library.jpg",["leaf branch","mountain peak","ocean wave","forest trees","flower bloom","sunset sky","waterfall","butterfly garden","pine cone","rain cloud"]],
["Animals","ai-art.jpg",["lion","eagle","butterfly","horse","cat","owl","deer","fox","panda","fish"]],
["Food","social.jpg",["burger","coffee cup","pizza slice","cake","fruit bowl","ice cream","chef hat","restaurant menu","juice glass","croissant"]],
["Sports","motion.jpg",["football","trophy cup","runner","dumbbell","basketball","cricket bat","medal","bicycle","boxing gloves","tennis racket"]],
["Education","cv.jpg",["open book","graduation cap","pencil","school bus","backpack","globe","certificate","abc blocks","microscope","notebook"]],
["Medical","web.jpg",["stethoscope","heart pulse","pharmacy cross","medical kit","dna strand","syringe","ambulance","tooth","pill bottle","health shield"]],
["Travel","motion.jpg",["airplane","passport","map pin","suitcase","compass","camera","beach umbrella","mountain cabin","train","hot air balloon"]],
["Music","studio.jpg",["guitar","headphones","microphone","vinyl record","piano keys","drum kit","music note","speaker","violin","dj mixer"]],
["Fashion","packaging.jpg",["dress","sunglasses","handbag","sneaker","watch","perfume bottle","hat","jacket","jewelry ring","makeup kit"]],
["Real Estate","web.jpg",["house key","apartment building","floor plan","sold sign","roof house","city skyline","door key","villa","office building","home loan"]],
["Automotive","motion.jpg",["sports car","motorcycle","steering wheel","car key","electric car","truck","speedometer","tire","garage tools","race flag"]],
["Holidays","ai-art.jpg",["eid greeting","christmas tree","birthday cake","fireworks","diwali diya","new year banner","valentine heart","halloween pumpkin","ramadan lantern","party balloons"]]];
var STYLES=["3D","Flat","Golden","Minimal","Vintage","Neon","Watercolor","Line Art","Gradient","Isometric","Hand Drawn","Luxury"];
var TYPES=["PNG","Vector","Template"];
var KINDS={PNG:["PNG Clipart","Transparent PNG","PNG Pack"],Vector:["Vector Illustration","SVG Pack","Vector Set"],Template:["Template Kit","Design Template","Template Pack"]};
var GRADS=["linear-gradient(135deg,#7047EB,#19C8D8)","linear-gradient(135deg,#F59E0B,#EF4444)","linear-gradient(135deg,#10B981,#19C8D8)","linear-gradient(135deg,#EC4899,#7047EB)","linear-gradient(135deg,#3B82F6,#8B5CF6)","linear-gradient(135deg,#F97316,#FACC15)"];
var seed=42;function rnd(){seed=(seed*1103515245+12345)%2147483648;return seed/2147483648}
var items=(D.resources||[]).map(function(r){return{title:r.title,type:r.type,cat:r.cat,img:CATS.filter(function(c){return c[0]===r.cat}).map(function(c){return c[1]})[0]||"library.jpg",hue:0,size:r.size,format:r.format,grad:r.grad,kw:(r.title+" "+r.cat+" "+r.type).toLowerCase()}});
CATS.forEach(function(c){
 for(var i=0;i<100;i++){
  var subj=c[2][i%c[2].length],style=STYLES[Math.floor(rnd()*STYLES.length)],type=TYPES[Math.floor(rnd()*3)];
  var kind=KINDS[type][Math.floor(rnd()*3)];
  var title=style+" "+subj.replace(/\b\w/g,function(m){return m.toUpperCase()})+" "+kind+" "+(Math.floor(i/c[2].length)+1);
  items.push({title:title,type:type,cat:c[0],img:c[1],hue:Math.floor(rnd()*360),size:(0.8+rnd()*17).toFixed(1)+" MB",format:type==="PNG"?"PNG · SVG":type==="Vector"?"SVG · EPS":"PSD · AI",grad:GRADS[Math.floor(rnd()*GRADS.length)],kw:(title+" "+c[0]+" "+subj+" "+style+" "+type).toLowerCase()});
 }
});
var filter="All",query="",shown=48;
function matches(it){if(filter!=="All"&&it.type!==filter)return false;if(!query)return true;return query.split(/\s+/).every(function(w){return it.kw.indexOf(w)>-1})}
function card(it){return '<div class="card"><img class="card-img" src="assets/img/'+it.img+'" alt="'+esc(it.title)+'" loading="lazy" style="filter:hue-rotate('+it.hue+'deg)"><div class="between"><span class="pill">'+esc(it.type)+'</span><span class="small muted">'+esc(it.cat)+'</span></div><h3 style="margin-top:10px">'+esc(it.title)+'</h3><div class="meta"><span>'+esc(it.format)+'</span><span>'+esc(it.size)+'</span><span>Creative Hub sample asset</span></div><div class="chips"><button class="btn sm" data-dl-svg="'+esc(it.title)+'" data-grad="'+esc(it.grad)+'">SVG</button><button class="btn sm ghost" data-dl-png="'+esc(it.title)+'" data-grad="'+esc(it.grad)+'">PNG</button><button class="btn sm ghost" data-fav="'+esc(it.title)+'">♡ Save</button></div></div>'}
function render(){var list=items.filter(matches);grid.innerHTML=list.slice(0,shown).map(card).join("")||'<p class="muted">No resources match your search. Try another word.</p>';var c=$("#lib-count");if(c)c.textContent=list.length.toLocaleString()+" resources"+(query?' for "'+query+'"':"")+" — showing "+Math.min(shown,list.length).toLocaleString();var m=$("#lib-more");if(m)m.style.display=shown<list.length?"":"none"}
var inp=$("#lib-search");if(inp)inp.addEventListener("input",function(){query=inp.value.trim().toLowerCase();shown=48;render()});
$$("#lib-chips [data-lib-filter]").forEach(function(ch){ch.addEventListener("click",function(){$$("#lib-chips .chip").forEach(function(x){x.classList.remove("on")});ch.classList.add("on");filter=ch.getAttribute("data-lib-filter");shown=48;render()})});
var more=$("#lib-more");if(more)more.addEventListener("click",function(){shown+=48;render()});
grid.addEventListener("click",function(e){var b=e.target.closest("[data-dl-svg],[data-dl-png],[data-fav]");if(!b)return;
 if(b.hasAttribute("data-dl-svg")){var t=b.getAttribute("data-dl-svg");download(t.replace(/[^a-z0-9]+/gi,"-")+".svg",new Blob([assetSVG(t,b.getAttribute("data-grad")||"")],{type:"image/svg+xml"}));toast("SVG downloaded")}
 else if(b.hasAttribute("data-dl-png")){var t2=b.getAttribute("data-dl-png"),img=new Image();img.onload=function(){var c=document.createElement("canvas");c.width=1200;c.height=800;c.getContext("2d").drawImage(img,0,0,1200,800);c.toBlob(function(bl){download(t2.replace(/[^a-z0-9]+/gi,"-")+".png",bl);toast("PNG downloaded")})};img.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(assetSVG(t2,b.getAttribute("data-grad")||""))}
 else{var f=lsGet("favs",[]),t3=b.getAttribute("data-fav"),i=f.indexOf(t3);if(i>-1){f.splice(i,1);toast("Removed from favourites")}else{f.push(t3);toast("Saved to favourites")}lsSet("favs",f)}});
render();
})();

/* Font catalog: live Google Fonts list with designed poster previews */
(function(){
var grid=$("#font-grid");if(!grid)return;
var CATMAP={"sans-serif":"Sans Serif","serif":"Serif","display":"Display","handwriting":"Handwritten","monospace":"Monospace"};
var CATIMG={"Sans Serif":"studio.jpg","Serif":"print.jpg","Display":"ai-art.jpg","Script":"library.jpg","Handwritten":"social.jpg","Monospace":"web.jpg","Arabic":"library.jpg"};
var FALLBACK=[["Roboto","Sans Serif"],["Open Sans","Sans Serif"],["Lato","Sans Serif"],["Raleway","Sans Serif"],["Ubuntu","Sans Serif"],["Nunito","Sans Serif"],["Work Sans","Sans Serif"],["Rubik","Sans Serif"],["Barlow","Sans Serif"],["Karla","Sans Serif"],["Mulish","Sans Serif"],["PT Sans","Sans Serif"],["Noto Sans","Sans Serif"],["Source Sans 3","Sans Serif"],["Fira Sans","Sans Serif"],["Cabin","Sans Serif"],["Hind","Sans Serif"],["Titillium Web","Sans Serif"],["Heebo","Sans Serif"],["IBM Plex Sans","Sans Serif"],["DM Sans","Sans Serif"],["Libre Franklin","Sans Serif"],["Archivo","Sans Serif"],["Assistant","Sans Serif"],["Public Sans","Sans Serif"],["Outfit","Sans Serif"],["Sora","Sans Serif"],["Space Grotesk","Sans Serif"],["Lexend","Sans Serif"],["Quicksand","Sans Serif"],["Josefin Sans","Sans Serif"],["Comfortaa","Sans Serif"],["Exo 2","Sans Serif"],["Rajdhani","Sans Serif"],["Teko","Sans Serif"],["Abel","Sans Serif"],["Dosis","Sans Serif"],["Varela Round","Sans Serif"],["Kanit","Sans Serif"],["Prompt","Sans Serif"],["Sarabun","Sans Serif"],["Merriweather","Serif"],["Lora","Serif"],["PT Serif","Serif"],["Noto Serif","Serif"],["Crimson Pro","Serif"],["EB Garamond","Serif"],["Libre Baskerville","Serif"],["Zilla Slab","Serif"],["Bitter","Serif"],["Arvo","Serif"],["Roboto Slab","Serif"],["Source Serif 4","Serif"],["Spectral","Serif"],["Newsreader","Serif"],["Fraunces","Serif"],["Domine","Serif"],["Vollkorn","Serif"],["Cinzel","Serif"],["Marcellus","Serif"],["Cormorant","Serif"],["Anton","Display"],["Archivo Black","Display"],["Alfa Slab One","Display"],["Righteous","Display"],["Fredoka","Display"],["Luckiest Guy","Display"],["Bangers","Display"],["Chewy","Display"],["Lobster","Display"],["Russo One","Display"],["Bungee","Display"],["Monoton","Display"],["Audiowide","Display"],["Orbitron","Display"],["Michroma","Display"],["Syncopate","Display"],["Ultra","Display"],["Passion One","Display"],["Carter One","Display"],["Sigmar One","Display"],["Great Vibes","Script"],["Alex Brush","Script"],["Allura","Script"],["Sacramento","Script"],["Satisfy","Script"],["Courgette","Script"],["Cookie","Script"],["Pinyon Script","Script"],["Caveat","Handwritten"],["Kalam","Handwritten"],["Shadows Into Light","Handwritten"],["Patrick Hand","Handwritten"],["Indie Flower","Handwritten"],["Amatic SC","Handwritten"],["Permanent Marker","Handwritten"],["Roboto Mono","Monospace"],["Space Mono","Monospace"],["JetBrains Mono","Monospace"],["Fira Code","Monospace"],["IBM Plex Mono","Monospace"],["Source Code Pro","Monospace"],["Ubuntu Mono","Monospace"],["Courier Prime","Monospace"],["Cairo","Arabic"],["Tajawal","Arabic"],["Almarai","Arabic"],["Noto Naskh Arabic","Arabic"],["Noto Nastaliq Urdu","Arabic"],["Scheherazade New","Arabic"],["Lateef","Arabic"],["Harmattan","Arabic"],["Mirza","Arabic"],["El Messiri","Arabic"],["Rakkas","Arabic"],["Aref Ruqaa","Arabic"],["Lemonada","Arabic"],["Mada","Arabic"],["Changa","Arabic"],["Reem Kufi","Arabic"],["Markazi Text","Arabic"],["Noto Kufi Arabic","Arabic"]];
var fonts=[],filter="All",query="",shown=24,loadedCss={};
function sampleText(){var t=$("#font-text");return (t&&t.value.trim())||"Creative Hub Creative"}
function sampleSize(){var s=$("#font-size");return s?s.value:34}
function loadCss(list){var need=list.filter(function(f){return !loadedCss[f.name]});if(!need.length)return;need.forEach(function(f){loadedCss[f.name]=1});var l=document.createElement("link");l.rel="stylesheet";l.href="https://fonts.googleapis.com/css2?"+need.map(function(f){return "family="+encodeURIComponent(f.name).replace(/%20/g,"+")}).join("&")+"&display=swap";document.head.appendChild(l)}
function matches(f){if(filter!=="All"){if(filter==="Arabic"){if(!f.arabic)return false}else if(f.cat!==filter)return false}if(!query)return true;return query.split(/\s+/).every(function(w){return f.kw.indexOf(w)>-1})}
function card(f,i){var img=CATIMG[f.arabic&&filter==="Arabic"?"Arabic":f.cat]||"studio.jpg";var slug=f.name.replace(/ /g,"+");return '<div class="font-card"><div class="font-poster" style="background-image:url(assets/img/'+img+')"><span class="poster-tag">'+esc(f.arabic?"Arabic · "+f.cat:f.cat)+'</span><div class="poster-name" style="font-family:\''+esc(f.name)+'\',sans-serif">'+esc(f.name)+'</div><div class="poster-sample font-prev" style="font-family:\''+esc(f.name)+'\',sans-serif;font-size:'+sampleSize()+'px">'+esc(sampleText())+'</div><div class="poster-foot">Creative Hub Fonts</div></div><div class="between"><b>'+esc(f.name)+'</b><span class="pill">'+esc(f.cat)+'</span></div><p class="small muted">Open licence · via Google Fonts'+(f.arabic?" · Arabic/Urdu subset":"")+'</p><p style="margin-top:12px"><a class="btn sm ghost" href="https://fonts.google.com/specimen/'+slug+'" target="_blank" rel="noopener">Download Font</a> <button class="btn sm ghost" data-poster="'+esc(f.name)+'">Poster PNG</button> <button class="btn sm ghost" data-fav="'+esc(f.name)+' font">♡ Save</button></p></div>'}
function render(){var list=fonts.filter(matches);var slice=list.slice(0,shown);loadCss(slice);grid.innerHTML=slice.map(card).join("")||'<p class="muted">No fonts match your search. Try another word.</p>';var c=$("#font-count");if(c)c.textContent=list.length.toLocaleString()+" fonts"+(query?' for "'+query+'"':"")+" — showing "+Math.min(shown,list.length).toLocaleString();var m=$("#font-more");if(m)m.style.display=shown<list.length?"":"none"}
function setFonts(list){fonts=list;render()}
var inp=$("#font-search");if(inp)inp.addEventListener("input",function(){query=inp.value.trim().toLowerCase();shown=24;render()});
$$("#font-chips [data-font-filter]").forEach(function(ch){ch.addEventListener("click",function(){$$("#font-chips .chip").forEach(function(x){x.classList.remove("on")});ch.classList.add("on");filter=ch.getAttribute("data-font-filter");shown=24;render()})});
var more=$("#font-more");if(more)more.addEventListener("click",function(){shown+=24;render()});
grid.addEventListener("click",function(e){var b=e.target.closest("[data-poster],[data-fav]");if(!b)return;
 if(b.hasAttribute("data-fav")){var f=lsGet("favs",[]),t=b.getAttribute("data-fav"),i=f.indexOf(t);if(i>-1){f.splice(i,1);toast("Removed from favourites")}else{f.push(t);toast("Saved to favourites")}lsSet("favs",f);return}
 var name=b.getAttribute("data-poster");loadCss([{name:name}]);
 var draw=function(){var c=document.createElement("canvas");c.width=1200;c.height=800;var x=c.getContext("2d");var g=x.createLinearGradient(0,0,1200,800);g.addColorStop(0,"#101426");g.addColorStop(.55,"#25204A");g.addColorStop(1,"#7047EB");x.fillStyle=g;x.fillRect(0,0,1200,800);x.fillStyle="rgba(255,255,255,.12)";x.beginPath();x.arc(1050,120,260,0,7);x.fill();x.beginPath();x.arc(120,720,190,0,7);x.fill();x.textAlign="center";x.fillStyle="#fff";x.font='90px "'+name+'", sans-serif';x.fillText(name,600,380,1040);x.font='44px "'+name+'", sans-serif';x.fillStyle="rgba(255,255,255,.9)";x.fillText(sampleText(),600,470,1040);x.font="700 22px Arial";x.fillStyle="rgba(255,255,255,.65)";x.fillText("C R E A T I V E   H U B   F O N T S",600,720);c.toBlob(function(bl){download(name.replace(/[^a-z0-9]+/gi,"-")+"-poster.png",bl);toast("Poster downloaded")})};
 if(document.fonts&&document.fonts.load){document.fonts.load('90px "'+name+'"').then(draw).catch(draw)}else draw()});
function fromList(raw){return raw.map(function(m){var cat=CATMAP[m.category]||"Sans Serif";var ar=(m.subsets||[]).indexOf("arabic")>-1;if(m.category==="handwriting"&&/script/i.test(m.family))cat="Script";return{name:m.family,cat:cat,arabic:ar,kw:(m.family+" "+cat+(ar?" arabic urdu":"")).toLowerCase()}})}
fetch("https://api.fontsource.org/v1/fonts").then(function(r){if(!r.ok)throw new Error("bad");return r.json()}).then(function(d){
 var list=fromList(Array.isArray(d)?d:[]);
 if(list.length<200)throw new Error("short");
 setFonts(list);
}).catch(function(){
 fetch("https://fonts.google.com/metadata/fonts").then(function(r){if(!r.ok)throw new Error("bad");return r.json()}).then(function(d){
  var list=fromList(d.familyMetadataList||[]);
  if(list.length<200)throw new Error("short");
  setFonts(list);
 }).catch(function(){setFonts(FALLBACK.map(function(f){return{name:f[0],cat:f[1],arabic:f[1]==="Arabic",kw:(f[0]+" "+f[1]).toLowerCase()}}))});
});
})();

/* Blog reader */
$$("[data-post]").forEach(function(b){b.addEventListener("click",function(){var p=(D.posts||[])[parseInt(b.getAttribute("data-post"),10)];if(p)nxModal('<span class="pill">'+esc(p.cat)+'</span><h2 style="margin:12px 0">'+esc(p.title)+'</h2><p class="muted small">'+p.mins+' min read</p><p style="margin-top:14px">'+esc(p.body)+'</p><p style="margin-top:18px"><button class="btn sm" onclick="nxCloseModal()">Close</button></p>')})});

/* Portfolio detail */
$$("[data-project]").forEach(function(b){b.addEventListener("click",function(){var p=(D.portfolio||[])[parseInt(b.getAttribute("data-project"),10)];if(p)nxModal('<div class="art" style="background:'+p.grad+'"><span>'+esc(p.title)+'</span></div><span class="pill">'+esc(p.cat)+'</span><h2 style="margin:12px 0">'+esc(p.title)+'</h2><p>'+esc(p.desc)+'</p><p class="muted" style="margin-top:10px">Client: '+esc(p.client)+'</p><p style="margin-top:16px"><a class="btn sm" href="contact.html">Start a similar project</a></p>')})});

/* Service quote */
$$("[data-quote]").forEach(function(b){b.addEventListener("click",function(){location.href="contact.html?service="+encodeURIComponent(b.getAttribute("data-quote"))})});
var qs=new URLSearchParams(location.search).get("service");if(qs){var sel=$("#service-select");if(sel)sel.value=qs}
})();

/* ---------- Creative Studio tools ---------- */
(function(){
"use strict";
var $=function(s,c){return (c||document).querySelector(s)};
function lsGet(k,f){try{var v=localStorage.getItem("nx_"+k);return v?JSON.parse(v):f}catch(e){return f}}
function lsSet(k,v){try{localStorage.setItem("nx_"+k,JSON.stringify(v))}catch(e){}}
function toast(m){if(window.nxToast)window.nxToast(m)}
function download(name,blob){var a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},800)}

/* Colour palette */
var palBtn=$("#palette-gen");
function hsl(h,s,l){return "hsl("+h+","+s+"%,"+l+"%)"}
function hexFromHsl(h,s,l){s/=100;l/=100;var c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs(((h/60)%2)-1)),m=l-c/2,r=0,g=0,b=0;if(h<60){r=c;g=x}else if(h<120){r=x;g=c}else if(h<180){g=c;b=x}else if(h<240){g=x;b=c}else if(h<300){r=x;b=c}else{r=c;b=x}function t(v){return ("0"+Math.round((v+m)*255).toString(16)).slice(-2)}return "#"+t(r)+t(g)+t(b)}
function genPalette(){var base=Math.floor(Math.random()*360);var cols=[hexFromHsl(base,72,46),hexFromHsl((base+40)%360,80,55),hexFromHsl((base+180)%360,70,50),hexFromHsl(base,30,88),hexFromHsl(base,45,16)];var box=$("#palette");if(!box)return;box.innerHTML=cols.map(function(c){return '<div class="swatch" data-hex="'+c+'" style="background:'+c+'" title="Click to copy">'+c+'</div>'}).join("");box.querySelectorAll(".swatch").forEach(function(s){s.addEventListener("click",function(){navigator.clipboard&&navigator.clipboard.writeText(s.getAttribute("data-hex"));toast("Copied "+s.getAttribute("data-hex"))})})}
if(palBtn){palBtn.addEventListener("click",genPalette);genPalette()}

/* QR code (local library, loaded on studio page) */
var qrBtn=$("#qr-gen");
if(qrBtn){qrBtn.addEventListener("click",function(){var txt=$("#qr-text").value.trim()||"https://nexora";var out=$("#qr-out");try{var qr=qrcode(0,"M");qr.addData(txt);qr.make();out.innerHTML=qr.createSvgTag({cellSize:6,margin:8});var dl=$("#qr-dl");dl.classList.remove("hidden");dl.onclick=function(){download("creative-hub-qr.svg",new Blob([out.innerHTML],{type:"image/svg+xml"}))}}catch(e){toast("QR library unavailable — check connection")}})}
/* Referral QR reuses same lib */
var rq=$("#ref-qr");if(rq&&window.qrcode){try{var code=lsGet("refcode","NEXORA-"+Math.random().toString(36).slice(2,8).toUpperCase());lsSet("refcode",code);var link=location.origin+location.pathname.replace(/[^/]*$/,"")+"login.html?ref="+code;var el=$("#ref-link");if(el)el.value=link;var cEl=$("#ref-code");if(cEl)cEl.textContent=code;var qr2=qrcode(0,"M");qr2.addData(link);qr2.make();rq.innerHTML=qr2.createSvgTag({cellSize:5,margin:6})}catch(e){}}

/* DPI calculator */
var dpiBtn=$("#dpi-calc");
if(dpiBtn){dpiBtn.addEventListener("click",function(){var w=parseFloat($("#dpi-w").value),h=parseFloat($("#dpi-h").value),d=parseFloat($("#dpi-d").value);if(!w||!h||!d){toast("Enter width, height and DPI");return}$("#dpi-out").innerHTML="<b>"+Math.round(w*d)+" × "+Math.round(h*d)+" px</b> at "+d+" DPI ("+w+"×"+h+" inches)"})}
/* RGB -> CMYK */
var cmykBtn=$("#cmyk-calc");
if(cmykBtn){cmykBtn.addEventListener("click",function(){var hex=$("#cmyk-hex").value.trim().replace("#","");if(hex.length!==6){toast("Enter a 6-digit hex colour");return}var r=parseInt(hex.slice(0,2),16)/255,g=parseInt(hex.slice(2,4),16)/255,b=parseInt(hex.slice(4,6),16)/255;var k=1-Math.max(r,g,b);var c=k===1?0:(1-r-k)/(1-k),m=k===1?0:(1-g-k)/(1-k),y=k===1?0:(1-b-k)/(1-k);$("#cmyk-out").innerHTML="<b>C "+Math.round(c*100)+"% · M "+Math.round(m*100)+"% · Y "+Math.round(y*100)+"% · K "+Math.round(k*100)+"%</b> (reference conversion — confirm with your printer profile)"})}

/* Image tools: compress / convert / resize via canvas */
var imgFile=$("#img-file"),imgCanvas=$("#img-canvas"),imgState=null;
if(imgFile){imgFile.addEventListener("change",function(){var f=imgFile.files[0];if(!f)return;var img=new Image();img.onload=function(){imgState=img;drawImg()};img.src=URL.createObjectURL(f)})}
function drawImg(){if(!imgState||!imgCanvas)return;var maxW=parseInt(($("#img-w")||{}).value,10)||imgState.width;var scale=Math.min(1,maxW/imgState.width);imgCanvas.width=Math.round(imgState.width*scale);imgCanvas.height=Math.round(imgState.height*scale);imgCanvas.getContext("2d").drawImage(imgState,0,0,imgCanvas.width,imgCanvas.height);var info=$("#img-info");if(info)info.textContent=imgCanvas.width+" × "+imgCanvas.height+" px"}
var imgApply=$("#img-apply");if(imgApply)imgApply.addEventListener("click",drawImg);
var imgDl=$("#img-dl");if(imgDl){imgDl.addEventListener("click",function(){if(!imgState){toast("Upload an image first");return}var fmt=($("#img-fmt")||{}).value||"image/png";var q=parseFloat(($("#img-q")||{}).value)||0.9;imgCanvas.toBlob(function(b){download("creative-hub-image."+(fmt==="image/png"?"png":fmt==="image/webp"?"webp":"jpg"),b);toast("Image downloaded")},fmt,q)})}

/* Attention heatmap — local saliency approximation, labelled as prediction */
var hmFile=$("#hm-file"),hmCanvas=$("#hm-canvas");
if(hmFile){hmFile.addEventListener("change",function(){var f=hmFile.files[0];if(!f)return;var img=new Image();img.onload=function(){var w=520,h=Math.round(520*img.height/img.width);hmCanvas.width=w;hmCanvas.height=h;var ctx=hmCanvas.getContext("2d");ctx.drawImage(img,0,0,w,h);var data=ctx.getImageData(0,0,w,h).data;var heat=document.createElement("canvas");heat.width=w;heat.height=h;var hx=heat.getContext("2d");for(var y=0;y<h;y+=6){for(var x=0;x<w;x+=6){var i=(y*w+x)*4;var r=data[i],g=data[i+1],b=data[i+2];var mx=Math.max(r,g,b),mn=Math.min(r,g,b);var sat=mx===0?0:(mx-mn)/mx;var lum=(r+g+b)/765;var score=sat*0.6+Math.abs(lum-0.5)*0.8;if(score>0.45){var rad=score*46;var gr=hx.createRadialGradient(x,y,0,x,y,rad);gr.addColorStop(0,"rgba(255,60,40,"+(score*0.75)+")");gr.addColorStop(0.5,"rgba(255,180,0,"+(score*0.4)+")");gr.addColorStop(1,"rgba(255,220,0,0)");hx.fillStyle=gr;hx.fillRect(x-rad,y-rad,rad*2,rad*2)}}}ctx.drawImage(heat,0,0);var tip=$("#hm-tip");if(tip)tip.textContent="Prediction only (not eye-tracking): warm areas likely attract first attention. Keep your headline and call-to-action inside or near a warm zone, and reduce competing saturated elements."};img.src=URL.createObjectURL(f)})}

/* Template logo maker — real SVG output */
var logoBtn=$("#logo-gen");
if(logoBtn){logoBtn.addEventListener("click",function(){var name=$("#logo-name").value.trim()||"Creative Hub";var style=$("#logo-style").value;var c1=$("#logo-c1").value,c2=$("#logo-c2").value;var initial=name.charAt(0).toUpperCase();var mark=style==="circle"?'<circle cx="90" cy="90" r="70" fill="url(#g)"/><text x="90" y="112" font-family="Arial" font-size="72" font-weight="bold" fill="#fff" text-anchor="middle">'+initial+'</text>':style==="hex"?'<polygon points="90,20 150,55 150,125 90,160 30,125 30,55" fill="url(#g)"/><text x="90" y="112" font-family="Arial" font-size="66" font-weight="bold" fill="#fff" text-anchor="middle">'+initial+'</text>':'<rect x="25" y="25" width="130" height="130" rx="30" fill="url(#g)"/><text x="90" y="112" font-family="Arial" font-size="72" font-weight="bold" fill="#fff" text-anchor="middle">'+initial+'</text>';var svg='<svg xmlns="http://www.w3.org/2000/svg" width="640" height="180"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="'+c1+'"/><stop offset="1" stop-color="'+c2+'"/></linearGradient></defs>'+mark+'<text x="185" y="100" font-family="Arial" font-size="52" font-weight="bold" fill="#101426">'+name.replace(/[<>&]/g,"")+'</text><text x="188" y="132" font-family="Arial" font-size="17" letter-spacing="4" fill="#7047EB">CREATIVE STUDIO</text></svg>';var out=$("#logo-out");out.innerHTML=svg;var dl=$("#logo-dl");dl.classList.remove("hidden");dl.onclick=function(){download("logo.svg",new Blob([svg],{type:"image/svg+xml"}))};toast("Logo concepts generated — download SVG")})}

/* Content generator — local templates (true AI copy needs API integration) */
var cgBtn=$("#cg-gen");
if(cgBtn){cgBtn.addEventListener("click",function(){var topic=$("#cg-topic").value.trim()||"your brand";var type=$("#cg-type").value;var out=[];if(type==="caption"){out=["✨ "+topic+" — made to be noticed. Tap to explore.","Your next favourite is here: "+topic+". Quality you can see, design you can feel.","Small details, big difference. Discover "+topic+" today."]}else if(type==="headline"){out=[topic+": Design That Sells","Meet "+topic+" — Built for Bold Brands","Why Everyone Is Talking About "+topic]}else if(type==="hashtags"){var w=topic.replace(/[^a-z0-9 ]/gi,"").split(" ").filter(Boolean);out=[w.map(function(x){return "#"+x}).join(" ")+" #design #branding #creative #nexora"]}else{out=[topic+" helps businesses stand out with professional design, clear messaging and a premium customer experience. From first impression to final delivery, every detail is crafted to build trust and drive results."]}$("#cg-out").innerHTML=out.map(function(t){return '<div class="notice" style="margin-bottom:10px">'+t.replace(/</g,"&lt;")+' <button class="btn sm ghost" style="float:right" data-copy="'+encodeURIComponent(t)+'">Copy</button></div>'}).join("");$("#cg-out").querySelectorAll("[data-copy]").forEach(function(b){b.addEventListener("click",function(){navigator.clipboard&&navigator.clipboard.writeText(decodeURIComponent(b.getAttribute("data-copy")));toast("Copied")})})})}

/* Prompt library copy */
document.querySelectorAll("[data-prompt]").forEach(function(b){b.addEventListener("click",function(){navigator.clipboard&&navigator.clipboard.writeText(b.getAttribute("data-prompt"));toast("Prompt copied")})});

/* Font preview controls */
var fpText=$("#font-text"),fpSize=$("#font-size");
function applyFont(){var t=fpText?fpText.value:"Creative Hub Creative";var s=fpSize?fpSize.value:34;document.querySelectorAll(".font-prev").forEach(function(el){el.textContent=t||"Creative Hub Creative";el.style.fontSize=s+"px"})}
if(fpText){fpText.addEventListener("input",applyFont);fpSize.addEventListener("input",applyFont);applyFont()}

/* ---------- CV Builder ---------- */
var cvForm=$("#cv-form");
if(cvForm){function renderCV(){var g=function(id){var e=$(id);return e?e.value:""};var skills=g("#cv-skills").split(",").map(function(s){return s.trim()}).filter(Boolean);var sheet=$("#cv-sheet");sheet.innerHTML='<h2>'+(g("#cv-name")||"Your Name").replace(/</g,"&lt;")+'</h2><div class="role">'+(g("#cv-role")||"Graphic Designer").replace(/</g,"&lt;")+'</div><p class="muted small" style="margin-top:6px">'+(g("#cv-contact")||"email · phone · city").replace(/</g,"&lt;")+'</p><h4>Summary</h4><p>'+(g("#cv-summary")||"Write a short professional summary.").replace(/</g,"&lt;")+'</p><h4>Experience</h4><p>'+(g("#cv-exp")||"Your experience will appear here.").replace(/</g,"&lt;").replace(/\n/g,"<br>")+'</p><h4>Education</h4><p>'+(g("#cv-edu")||"Your education will appear here.").replace(/</g,"&lt;")+'</p><h4>Skills</h4><p>'+(skills.length?skills.map(function(s){return '<span class="pill" style="margin:2px">'+s.replace(/</g,"&lt;")+'</span>'}).join(" "):"Add skills separated by commas")+'</p>'}cvForm.addEventListener("input",renderCV);renderCV();var cvDl=$("#cv-dl");if(cvDl)cvDl.addEventListener("click",function(){download("cv.html",new Blob(['<!DOCTYPE html><html><head><meta charset="utf-8"><title>CV</title><style>body{font-family:Arial;max-width:760px;margin:40px auto;padding:20px;color:#101426}h4{color:#7047EB;text-transform:uppercase;letter-spacing:.08em}</style></head><body>'+$("#cv-sheet").innerHTML+'</body></html>'],{type:"text/html"}));toast("CV downloaded — open it and print to PDF")});var cvPrint=$("#cv-print");if(cvPrint)cvPrint.addEventListener("click",function(){window.print()})}

/* ---------- Website Builder + real ZIP export ---------- */
var wbForm=$("#wb-form");
function siteFiles(){var g=function(id){var e=$(id);return e?e.value:""};var name=(g("#wb-name")||"My Business").replace(/</g,"&lt;");var tag=(g("#wb-tag")||"Welcome").replace(/</g,"&lt;");var about=(g("#wb-about")||"About us.").replace(/</g,"&lt;");var services=g("#wb-services").split("\n").map(function(s){return s.trim()}).filter(Boolean);var contact=(g("#wb-contact")||"hello@example.com").replace(/</g,"&lt;");var color=g("#wb-color")||"#7047EB";var svc=services.map(function(s){return '<div class="card"><h3>'+s.replace(/</g,"&lt;")+'</h3><p>Professional service, delivered with care.</p></div>'}).join("");var html='<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+name+'</title><link rel="stylesheet" href="style.css"></head><body><header><b>'+name+'</b><nav><a href="#about">About</a><a href="#services">Services</a><a href="#contact">Contact</a></nav></header><section class="hero"><h1>'+tag+'</h1><p>'+about+'</p><a class="btn" href="#contact">Contact Us</a></section><section id="services"><h2>Our Services</h2><div class="grid">'+svc+'</div></section><section id="about"><h2>About '+name+'</h2><p>'+about+'</p></section><section id="contact"><h2>Contact</h2><p>'+contact+'</p></section><footer>© '+name+' — generated with Creative Hub Website Builder</footer><script src="script.js"><\/script></body></html>';var css='body{font-family:Arial,sans-serif;margin:0;color:#101426;background:#F5F6FA}header{display:flex;justify-content:space-between;padding:18px 28px;background:#101426;color:#fff}header a{color:#fff;margin-left:16px;text-decoration:none}.hero{padding:70px 28px;text-align:center;background:linear-gradient(135deg,#101426,'+color+');color:#fff}.btn{display:inline-block;background:#fff;color:#101426;padding:12px 22px;border-radius:10px;text-decoration:none;font-weight:bold}section{max-width:1000px;margin:auto;padding:50px 24px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}.card{background:#fff;padding:20px;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.07)}footer{text-align:center;padding:24px;background:#101426;color:#fff}';return{name:name.replace(/[^a-z0-9]+/gi,"-").toLowerCase()||"website",html:html,css:css,js:'console.log("Site ready");',readme:"# "+name+"\n\nGenerated with Creative Hub Website Builder.\nOpen index.html in a browser or upload all files to any static host."}}
if(wbForm){var wbPrev=$("#wb-preview");function renderWB(){var f=siteFiles();wbPrev.innerHTML='<iframe title="Website preview" style="width:100%;height:460px;border:1px solid var(--line);border-radius:14px;background:#fff" srcdoc="'+f.html.replace(/"/g,"&quot;").replace("style.css","").replace('<link rel="stylesheet" href="">','<style>'+f.css+'</style>')+'"></iframe>'}wbForm.addEventListener("input",renderWB);renderWB();var wbZip=$("#wb-zip");if(wbZip)wbZip.addEventListener("click",function(){var f=siteFiles();if(window.JSZip){var zip=new JSZip();zip.file("index.html",f.html);zip.file("style.css",f.css);zip.file("script.js",f.js);zip.file("README.md",f.readme);zip.generateAsync({type:"blob"}).then(function(b){download(f.name+"-website.zip",b);toast("Website ZIP downloaded")})}else{download("index.html",new Blob([f.html],{type:"text/html"}));toast("ZIP library unavailable — HTML downloaded instead")}})}

/* ---------- Auth (local demo) ---------- */
var regForm=$("#reg-form"),loginForm=$("#login-form");
if(regForm){regForm.addEventListener("submit",function(e){e.preventDefault();var email=$("#reg-email").value.trim().toLowerCase();var users=lsGet("users",[]);if(users.some(function(u){return u.email===email})){toast("Account already exists — please login");return}users.push({name:$("#reg-name").value,username:$("#reg-user").value,email:email,pass:$("#reg-pass").value,type:$("#reg-type").value,at:new Date().toISOString()});lsSet("users",users);lsSet("session",{email:email,name:$("#reg-name").value});toast("Account created (local demo). Welcome!");setTimeout(function(){location.href="community.html"},900)})}
if(loginForm){loginForm.addEventListener("submit",function(e){e.preventDefault();var email=$("#li-email").value.trim().toLowerCase();var u=lsGet("users",[]).filter(function(x){return x.email===email&&x.pass===$("#li-pass").value})[0];if(!u){toast("No matching local account — register first");return}lsSet("session",{email:u.email,name:u.name});toast("Welcome back, "+u.name);setTimeout(function(){location.href="community.html"},900)})}
var session=lsGet("session",null);
document.querySelectorAll("[data-user-name]").forEach(function(el){el.textContent=session?session.name:"Guest"});
document.querySelectorAll("[data-logout]").forEach(function(b){b.addEventListener("click",function(){lsSet("session",null);toast("Logged out");setTimeout(function(){location.href="login.html"},700)})});

/* ---------- Marketplace ---------- */
var jobForm=$("#job-form");
if(jobForm){jobForm.addEventListener("submit",function(e){e.preventDefault();var jobs=lsGet("jobs",[]);jobs.unshift({title:$("#job-title").value,cat:$("#job-cat").value,budget:$("#job-budget").value,desc:$("#job-desc").value,status:"Open"});lsSet("jobs",jobs);toast("Job posted locally — visible below");renderJobs()});function renderJobs(){var box=$("#my-jobs");if(!box)return;var jobs=lsGet("jobs",[]);box.innerHTML=jobs.length?jobs.map(function(j){return '<div class="card"><div class="between"><h3>'+j.title.replace(/</g,"&lt;")+'</h3><span class="pill green">'+j.status+'</span></div><p>'+j.desc.replace(/</g,"&lt;")+'</p><div class="meta"><span>'+j.cat+'</span><span>'+j.budget+'</span></div></div>'}).join(""):'<p class="muted">No jobs posted yet in this browser.</p>'}renderJobs()}
document.querySelectorAll("[data-proposal]").forEach(function(b){b.addEventListener("click",function(){var s=lsGet("session",null);if(!s){toast("Login first to send a proposal");location.href="login.html";return}var p=lsGet("proposals",[]);p.unshift({job:b.getAttribute("data-proposal"),by:s.name,at:new Date().toISOString()});lsSet("proposals",p);toast("Proposal saved for: "+b.getAttribute("data-proposal"))})});

/* ---------- Earn tasks ---------- */
document.querySelectorAll("[data-apply]").forEach(function(b){b.addEventListener("click",function(){var t=lsGet("taskApps",[]);t.unshift({task:b.getAttribute("data-apply"),status:"Applied",at:new Date().toISOString()});lsSet("taskApps",t);toast("Applied — submit proof from My Tasks below");renderApps()})});
function renderApps(){var box=$("#my-tasks");if(!box)return;var t=lsGet("taskApps",[]);box.innerHTML=t.length?t.map(function(x,i){return '<div class="kv"><span>'+x.task.replace(/</g,"&lt;")+'</span><span><span class="pill amber">'+x.status+'</span> <button class="btn sm ghost" data-submit-proof="'+i+'">Submit proof</button></span></div>'}).join(""):'<p class="muted">No task applications yet.</p>';box.querySelectorAll("[data-submit-proof]").forEach(function(b){b.addEventListener("click",function(){var arr=lsGet("taskApps",[]);arr[parseInt(b.getAttribute("data-submit-proof"),10)].status="Submitted";lsSet("taskApps",arr);toast("Proof submitted for review");renderApps()})})}
renderApps();

/* ---------- Community local chat ---------- */
var chatForm=$("#chat-form");
if(chatForm){function renderChat(){var box=$("#chat-box");var msgs=lsGet("chat",[{from:"Creative Hub Team",text:"Welcome to the Creative Hub community demo. Messages here are stored locally in your browser until the real-time backend is connected.",at:new Date().toISOString()}]);box.innerHTML=msgs.map(function(m){var me=session&&m.from===session.name;return '<div class="msg'+(me?" me":"")+'"><b>'+m.from.replace(/</g,"&lt;")+'</b><br>'+m.text.replace(/</g,"&lt;")+'<small>'+new Date(m.at).toLocaleTimeString()+'</small></div>'}).join("");box.scrollTop=box.scrollHeight}chatForm.addEventListener("submit",function(e){e.preventDefault();var s=lsGet("session",null);if(!s){toast("Login first to chat");location.href="login.html";return}var msgs=lsGet("chat",[]);msgs.push({from:s.name,text:$("#chat-text").value,at:new Date().toISOString()});lsSet("chat",msgs);$("#chat-text").value="";renderChat()});renderChat()}

/* ---------- Referral wallet ---------- */
var ptsEl=$("#points-balance");if(ptsEl){var tx=lsGet("wallet",[{type:"Welcome bonus",amount:50,status:"Approved"}]);var bal=tx.filter(function(x){return x.status==="Approved"}).reduce(function(a,x){return a+x.amount},0);ptsEl.textContent=bal+" pts";var txBox=$("#wallet-tx");if(txBox)txBox.innerHTML=tx.map(function(x){return '<div class="kv"><span>'+x.type+'</span><span>'+x.amount+' pts · <span class="pill green">'+x.status+'</span></span></div>'}).join("")}
})();
