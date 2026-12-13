"""App Store tanıtım kareleri (1290x2796): oyunu 430x932 @3x açar, sahneleri kurar, başlıklı karelere çevirir.
Kullanım: python3 -I tools/magaza_ekran.py <çıktı klasörü>"""
import asyncio, os, sys, base64
from playwright.async_api import async_playwright
kok=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
URL='file://'+kok+'/index.html?test=1'
GUN="(()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()})()"
SADECE=sys.argv[2:] 
KARELER=[
 ('01-kes','Ağaç kes, odun topla','Testere kendiliğinden keser',0,"""__G.player.pos.set(1,0,-17.5);__G.player.rot=Math.PI;__G.player.stack.setCount(12)"""),
 ('02-hizar','Hızarda kereste yap','Odunu bırak, keresteyi al',0,"""__G.S.money=420;for(let i=0;i<4;i++)__G.buyPad();__G.input.setCount(34);__G.output.setCount(26);__G.player.pos.set(6.5,0,0.5);__G.player.rot=2.4"""),
 ('03-sat','Kamyonlara sat, kazan','Acil müşteriler iki kat öder',0,"""__G.S.money=1800;for(let i=0;i<7;i++)__G.buyPad();__G.sell.setCount(140);__G.player.pos.set(-2,0,10.2);__G.player.rot=-2.3;__G.player.stack.type="plank";__G.player.stack.setCount(10)"""),
 ('04-buyut','İşçi tut, ormanını büyüt','Traktörle 150 odun taşı',0,"""__G.S.money=9000;for(let i=0;i<11;i++)__G.buyPad();__G.input.setCount(50);__G.player.pos.set(3,0,-13);__G.player.rot=Math.PI;__G.player.stack.setCount(70)"""),
 ('05-mobilya','Mobilya atölyesi kur','Keresteden sandalye yap, 2 katına sat',0,"""__G.S.money=26000;for(let i=0;i<15;i++)__G.buyPad();__G.output.setCount(40);__G.fout.setCount(10);__G.fsell.setCount(8);__G.player.pos.set(12.5,0,8.2);__G.player.rot=-2.6"""),
 ('06-bolge','Karlı Dağ ve Tropik Orman','Üç bölge, her gün yeni ödül',1,"""__G.S.money=50000;for(let i=0;i<6;i++)__G.buyPad();__G.player.pos.set(0,0,-15);__G.player.rot=Math.PI;__G.player.stack.setCount(9)"""),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for ad,b1,b2,reg,kur in KARELER:
            if SADECE and ad not in SADECE: continue
            ctx=await b.new_context(viewport={'width':430,'height':932},device_scale_factor=3)
            await ctx.add_init_script("try{if(!sessionStorage.getItem('k')){localStorage.clear();sessionStorage.setItem('k','1');localStorage.setItem('kereste-ustasi-v1',JSON.stringify({region:%d,dl:%s,ds:1,mute:1,t:0}))}}catch(e){}"%(reg,GUN))
            pg=await ctx.new_page()
            await pg.goto(URL); await pg.wait_for_timeout(1200)
            await pg.click('#go',force=True); await pg.wait_for_timeout(400)
            await pg.evaluate(kur); await pg.wait_for_timeout(5500)
            if ad=='03-sat':
                await pg.wait_for_function("__G.trucks.some(t=>t.state==='load'&&t.got>=3)",timeout=30000)
            await pg.add_style_tag(content='#joy{display:none!important}')
            ham=os.path.join(out,ad+'-ham.png'); await pg.screenshot(path=ham)
            img=base64.b64encode(open(ham,'rb').read()).decode()
            fon='#2f6f2a,#163d14' if reg==0 else '#3f7fb0,#16324d'
            html=f'''<html><head><link href="file://{kok}/fonts/baloo2.css" rel="stylesheet"><style>
            html,body{{margin:0;width:430px;height:932px;overflow:hidden;background:linear-gradient(170deg,{fon.split(',')[0]},{fon.split(',')[1]});font-family:'Baloo 2';text-align:center}}
            h1{{margin:34px 16px 0;font-size:40px;line-height:1.02;font-weight:800;color:#fff0c8;text-shadow:0 3px 0 #5a3216}}
            p{{margin:6px 0 0;font-size:19px;font-weight:600;color:#e8f6dc}}
            .ph{{position:absolute;left:50%;top:176px;width:340px;height:737px;transform:translateX(-50%);border-radius:40px;overflow:hidden;border:7px solid #1b1b1b;box-shadow:0 18px 40px rgba(0,0,0,.45)}}
            .ph img{{width:100%;height:100%;object-fit:cover;display:block}}</style></head>
            <body><h1>{b1}</h1><p>{b2}</p><div class="ph"><img src="data:image/png;base64,{img}"></div></body></html>'''
            hp=os.path.join(out,ad+'.html'); open(hp,'w').write(html)
            pg2=await ctx.new_page(); await pg2.goto('file://'+hp); await pg2.wait_for_timeout(600)
            await pg2.screenshot(path=os.path.join(out,ad+'.png')); os.remove(hp)
            await ctx.close(); print('tamam',ad)
        await b.close()
asyncio.run(main())
