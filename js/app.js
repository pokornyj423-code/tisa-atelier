(function(){
  var C = window.TISA_CONFIG || {};
  var KEY = "tisa_cart_v1";
  function $(s,r){return (r||document).querySelector(s)}
  function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
  function fmt(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,"\u00a0")+"\u00a0Kč"}
  function load(){try{return JSON.parse(localStorage.getItem(KEY))||[]}catch(e){return []}}
  function save(c){try{localStorage.setItem(KEY,JSON.stringify(c))}catch(e){} count()}
  function find(id){var P=window.PRODUCTS||[];for(var i=0;i<P.length;i++)if(P[i].id===id)return P[i]}
  function count(bump){
    var n=0;load().forEach(function(i){n+=i.q});
    $$(".cartcount").forEach(function(b){b.textContent=n;b.classList.toggle("has",n>0);if(bump){b.classList.remove("bump");void b.offsetWidth;b.classList.add("bump")}});
  }
  function toast(html){
    var t=$("#toast");if(!t)return;t.innerHTML=html;t.classList.add("show");
    clearTimeout(t._t);t._t=setTimeout(function(){t.classList.remove("show")},4200);
  }
  function add(id,size){
    var c=load(),f=false;
    c.forEach(function(i){if(i.id===id&&i.s===size){i.q++;f=true}});
    if(!f)c.push({id:id,s:size,q:1});
    save(c);count(true);
  }
  // header
  var hdr=$(".hdr");
  function sc(){if(hdr)hdr.classList.toggle("is-scrolled",window.scrollY>10)}
  window.addEventListener("scroll",sc,{passive:true});sc();
  var bg=$(".burger"),menu=$(".menu");
  if(bg&&menu){bg.addEventListener("click",function(){
    var o=!menu.classList.contains("open");menu.classList.toggle("open",o);bg.setAttribute("aria-expanded",o);document.body.classList.toggle("lock",o);
  });$$("a",menu).forEach(function(a){a.addEventListener("click",function(){menu.classList.remove("open");bg.setAttribute("aria-expanded","false");document.body.classList.remove("lock")})})}
  // reveal
  var rv=$$(".rv");
  if("IntersectionObserver" in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{rootMargin:"0px 0px -8% 0px"});
    rv.forEach(function(el){io.observe(el)});
  } else rv.forEach(function(el){el.classList.add("in")});
  count();
  // newsletter + kontakt (nic se neukládá, jen náhled)
  var nl=$("#nl-form");
  if(nl){nl.addEventListener("submit",function(e){
    e.preventDefault();var m=$("#nl-msg"),em=$("input",nl).value.trim();
    var href="mailto:"+C.contactEmail+"?subject="+encodeURIComponent("Newsletter TIŠA – chci být v obraze")+"&body="+encodeURIComponent("Dobrý den, chci dostávat novinky z TIŠA. Můj e-mail: "+em);
    m.innerHTML="Děkujeme za zájem. Je to zatím náhled e-shopu a newsletter se teprve spouští, takže jsme váš e-mail <b>neuložili</b>. Napište nám prosím na <a href=\""+href+"\">"+C.contactEmail+"</a> a ozveme se, až prodej začne.";
    m.classList.add("show");
  })}
  var cf=$("#contact-form");
  if(cf){cf.addEventListener("submit",function(e){
    e.preventDefault();var d=new FormData(cf);
    var body=(d.get("zprava")||"")+"\n\n"+(d.get("jmeno")||"")+" ("+(d.get("email")||"")+")";
    window.location.href="mailto:"+C.contactEmail+"?subject="+encodeURIComponent("Zpráva z webu TIŠA")+"&body="+encodeURIComponent(body);
    var m=$("#contact-msg");m.innerHTML="Otevřeli jsme vám e-mailovou aplikaci s předvyplněnou zprávou. Pokud se nic nestalo, napište přímo na <a href=\"mailto:"+C.contactEmail+"\">"+C.contactEmail+"</a>.";m.classList.add("show");
  })}
  // katalog
  var chips=$$(".chip[data-cat]");
  if(chips.length){
    var cards=$$(".grid .card"),cnt=$("#cnt"),sel=$("#sort"),grid=$(".grid");
    function apply(cat){
      var n=0;cards.forEach(function(c){var ok=cat==="all"||c.getAttribute("data-cat")===cat;c.classList.toggle("hide",!ok);if(ok)n++});
      chips.forEach(function(b){b.classList.toggle("on",b.getAttribute("data-cat")===cat)});
      if(cnt)cnt.textContent=n+(n===1?" produkt":(n>1&&n<5?" produkty":" produktů"));
      try{history.replaceState(null,"","#"+cat)}catch(e){}
    }
    chips.forEach(function(b){b.addEventListener("click",function(){apply(b.getAttribute("data-cat"))})});
    if(sel)sel.addEventListener("change",function(){
      var arr=cards.slice(),v=sel.value;
      arr.sort(function(a,b){var pa=+a.getAttribute("data-price"),pb=+b.getAttribute("data-price"),ia=+a.getAttribute("data-i"),ib=+b.getAttribute("data-i");
        return v==="asc"?pa-pb:v==="desc"?pb-pa:ia-ib});
      arr.forEach(function(c){grid.appendChild(c)});
    });
    var h=(location.hash||"").slice(1);
    apply(chips.some(function(b){return b.getAttribute("data-cat")===h})?h:"all");
  }
  // detail produktu
  var pd=$("#pd");
  if(pd){
    var pid=pd.getAttribute("data-id"),size=null,sizes=$$(".sizes button",pd),box=$(".sizes",pd),hint=$("#hint");
    sizes.forEach(function(b){b.addEventListener("click",function(){
      size=b.getAttribute("data-s");sizes.forEach(function(x){x.classList.toggle("on",x===b)});box.classList.remove("err");hint.textContent="";
    })});
    if(sizes.length===1){sizes[0].click()}
    $("#add").addEventListener("click",function(){
      if(!size){box.classList.add("err");hint.textContent="Vyberte prosím velikost.";return}
      add(pid,size);
      toast("Přidáno do košíku <a href=\"kosik.html\">Zobrazit košík</a>");
    });
  }
  var gal=$(".gal");
  if(gal){gal.addEventListener("scroll",function(){var d=$$(".dots i"),k=Math.round(gal.scrollLeft/(gal.scrollWidth/d.length));d.forEach(function(x,j){x.classList.toggle("on",j===k)})},{passive:true})}
  // košík
  var cl=$("#cart-list");
  if(cl){
    function render(){
      var c=load().filter(function(i){return find(i.id)}),total=0;
      if(!c.length){cl.innerHTML="<div class=\"empty\"><p>Váš košík je zatím prázdný.</p><a class=\"btn btn-d\" href=\"katalog.html\">Prohlédnout kolekci</a></div>";$("#cart-sum").style.display="none";return}
      $("#cart-sum").style.display="block";
      var h="";
      c.forEach(function(i,idx){var p=find(i.id);total+=p.price*i.q;
        h+="<div class=\"ci\"><a href=\"produkt-"+p.id+".html\"><img src=\"img/"+p.img[0]+".webp\" alt=\""+p.name+"\" width=\"130\" height=\"173\" loading=\"lazy\"></a><div><h3><a href=\"produkt-"+p.id+".html\">"+p.name+"</a></h3><div class=\"m\">Velikost: "+i.s+"</div><div class=\"row\"><div class=\"qty\"><button data-a=\"-\" data-i=\""+idx+"\" aria-label=\"Ubrat\">−</button><span>"+i.q+"</span><button data-a=\"+\" data-i=\""+idx+"\" aria-label=\"Přidat\">+</button></div><b style=\"font-weight:400\">"+fmt(p.price*i.q)+"</b></div><button class=\"rm\" data-a=\"x\" data-i=\""+idx+"\">Odebrat</button></div></div>";
      });
      cl.innerHTML=h;$("#total").textContent=fmt(total);
    }
    cl.addEventListener("click",function(e){
      var b=e.target.closest("button[data-a]");if(!b)return;
      var c=load().filter(function(i){return find(i.id)}),i=+b.getAttribute("data-i"),a=b.getAttribute("data-a");
      if(a==="+")c[i].q++;else if(a==="-"){c[i].q--;if(c[i].q<1)c.splice(i,1)}else c.splice(i,1);
      save(c);render();
    });
    render();
    var dlg=$("#preview-dlg");
    $("#order").addEventListener("click",function(){if(dlg.showModal)dlg.showModal();else dlg.setAttribute("open","")});
    $$("[data-close]",dlg).forEach(function(b){b.addEventListener("click",function(){dlg.close?dlg.close():dlg.removeAttribute("open")})});
  }
  // Facebook pixel – načte se jen když je vyplněno ID v config.js
  if(C.facebookPixelId){
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");
    fbq("init",C.facebookPixelId);fbq("track","PageView");
  }
})();
