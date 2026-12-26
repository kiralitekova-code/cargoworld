# patch2_telegram.py — промокоды от бота + реферальная ссылка через чат бота
import re, sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('index.html')
html = path.read_text(encoding='utf-8')

BLOCK = """<!-- CW-PATCH:TG -->
<style>#cw-ref-card{display:none!important}</style>
<script>
(function(){
  var BOT='cargoworld_play_bot';
  if(window.CargoWorld&&window.CargoWorld.refresh)window.CargoWorld.refresh();
  function myCode(){try{return (meta.referral&&meta.referral.code)||''}catch(e){return ''}}
  function tgOpen(u){if(window.Telegram&&Telegram.WebApp&&Telegram.WebApp.openTelegramLink)Telegram.WebApp.openTelegramLink(u);else window.open(u,'_blank')}
  function openRef(){
    var link='https://t.me/'+BOT+'?start=ref_'+myCode();
    modal('<h2>🎁 Пригласить друзей</h2><p>Друг получает <b>+$1000</b> сразу, ты — <b>+$500</b> промокодом от бота за каждого друга.</p><div class="cw-ref-link">'+link+'</div><p class="cw-note">Сначала нажми «Подключить бота» — иначе бонус не придёт!</p>',[
      ['✈ Поделиться в Telegram',function(){tgOpen('https://t.me/share/url?url='+encodeURIComponent(link)+'&text='+encodeURIComponent('🏗 CargoWorld — строй дороги и вози грузы! Заходи по моей ссылке и получи +$1000:'))}],
      ['🤖 Подключить бота',function(){tgOpen('https://t.me/'+BOT+'?start='+myCode())}],
      ['📋 Копировать ссылку',function(){try{navigator.clipboard.writeText(link)}catch(e){}say('Ссылка скопирована')}],
      ['Закрыть',function(){}]
    ]);
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('[data-m="referrals"],[data-cw-ref]');
    if(!b)return;e.stopPropagation();e.preventDefault();openRef();
  },true);
  var oldR=render;
  render=function(){oldR();if(tab===3&&document.getElementById('body')){var old=document.getElementById('cw-promo-card');if(old)old.remove();var d=document.createElement('div');d.id='cw-promo-card';d.className='card';d.innerHTML='<b>🎟 Промокод от бота</b><p>Бот присылает код за каждого подтверждённого друга.</p><button data-cw-promo>Ввести промокод</button>';document.getElementById('body').appendChild(d)}};
  document.getElementById('pn').addEventListener('click',function(e){
    if(!e.target.closest('[data-cw-promo]'))return;
    modal('<h2>🎟 Промокод</h2><p>Код из сообщения бота</p><input id="cw-promo-in" autocomplete="off" style="width:min(320px,90%);padding:10px;border:2px solid #2e2723;border-radius:10px;font:700 16px Nunito,sans-serif;text-align:center" placeholder="CWB-XXXXXXXX">',[
      ['Активировать',function(){
        var el=document.getElementById('cw-promo-in'),v=((el&&el.value)||'').trim().toUpperCase();
        if(!/^CWB-[A-HJ-NP-Z2-9]{8}$/.test(v))return say('Неверный формат кода');
        meta.promoUsed=meta.promoUsed||[];
        if(meta.promoUsed.indexOf(v)>=0)return say('Этот код уже использован');
        meta.promoUsed.push(v);money+=500;save();say('+$500 за друга!');
      }],
      ['Закрыть',function(){}]
    ]);
  });
})();
</script>
<!-- /CW-PATCH:TG -->
"""

if '<!-- CW-PATCH:TG -->' in html:
    html = re.sub(r'<!-- CW-PATCH:TG -->.*?<!-- /CW-PATCH:TG -->\n?', lambda m: BLOCK, html, flags=re.S)
else:
    end = html.rfind('</body>')
    html = html[:end] + BLOCK + html[end:]

path.write_text(html, encoding='utf-8')
print('ГОТОВО:', path)
