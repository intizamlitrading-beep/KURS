(function(){
var T=window.Telegram&&Telegram.WebApp,tg=T&&T.platform!=='unknown';
if(tg){T.ready();T.expand()}
var native=tg&&T.isVersionAtLeast('6.1');
var page=location.pathname.split('/').pop()||'index.html';
function overlay(){var o=document.getElementById('ov');return o&&!o.hidden}
function inTab(){return page==='kabinet.html'&&typeof cur!=='undefined'&&cur&&cur!=='Meniń kurslarım'}
function need(){return page!=='index.html'&&page!=='KURS'||scrollY>300}
function back(){
 if(overlay())close_();
 else if(inTab())show('Meniń kurslarım');
 else if(page==='index.html'||page==='KURS'){history.replaceState(null,'',location.pathname+location.search);scrollTo({top:0,behavior:'smooth'})}
 else location.href='index.html';
}
var b;
if(native)T.BackButton.onClick(back);
else{b=document.createElement('button');b.id='back';b.textContent='←';b.title='Artqa';b.style.cssText='position:fixed;left:10px;bottom:62px;z-index:1000;width:44px;height:44px;border-radius:50%;border:1px solid #d9b46b;background:#0d1219ee;color:#e3be73;font-size:22px;cursor:pointer';b.onclick=back;document.body.appendChild(b)}
function upd(){var v=need()||overlay();if(native)T.BackButton[v?'show':'hide']();else b.style.display=v?'block':'none'}
addEventListener('scroll',upd,{passive:true});
new MutationObserver(upd).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']});
upd();
})();
