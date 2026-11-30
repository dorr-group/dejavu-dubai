import os
from playwright.sync_api import sync_playwright
S="/home/claude/dv/prod/stills2k"; O="/home/claude/dv/prod/carousel_day"
slides=[
 ("M_staff_setup.jpg",50,"cover",None),
 ("M_barista.jpg",60,"09:30","First coffee"),
 ("M_coffee_pour.jpg",55,"10:00","Refills, no rush"),
 ("M_three_gen.jpg",55,"11:30","Three generations, one table"),
 ("M_business.jpg",55,"13:00","Lunch that runs long"),
 ("M_group_wall.jpg",50,"16:00","Stories on the wall"),
 ("M_lanterns.jpg",55,"18:00","Lanterns on"),
 ("M_musicians.jpg",60,"20:30","Oud &amp; handpan"),
 ("M_dj_cassette.jpg",60,"22:00","The cassette comes out"),
 ("M_toast_dance.jpg",55,"23:30","Nobody's counting"),
]
CSS="""@font-face{font-family:Lora;src:url(file:///tmp/fonts/fontsource-lora-5.3.0/files/lora-latin-400-normal.woff2)}
@font-face{font-family:Lora;font-style:italic;src:url(file:///tmp/fonts/fontsource-lora-5.3.0/files/lora-latin-400-italic.woff2)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;background:#0b0806}
.bg{position:absolute;inset:0;background-size:cover}
.sh{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(to bottom,rgba(11,8,6,0),rgba(11,8,6,.7))}
.lab{position:absolute;left:72px;bottom:70px;color:#F1E2C6;font-family:Inter,Helvetica,Arial;font-size:26px;letter-spacing:6px;text-transform:uppercase}
.lab b{font-weight:500;opacity:.6;margin-right:18px}
.pg{position:absolute;right:72px;bottom:70px;color:#F1E2C6;font-family:Lora;font-style:italic;font-size:30px;opacity:.8}
.cv{position:absolute;left:72px;right:72px;bottom:110px;color:#F1E2C6;text-shadow:0 2px 30px rgba(0,0,0,.6)}
.cv .k{font-family:Inter,Helvetica,Arial;font-size:26px;letter-spacing:9px;text-transform:uppercase;opacity:.85;margin-bottom:22px}
.cv .t{font-family:Lora;font-size:124px;line-height:1;letter-spacing:-2px}.cv .t i{font-style:italic}
.cv .s{font-family:Inter,Helvetica,Arial;font-size:30px;margin-top:26px;opacity:.85}
"""
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
  for i,(f,y,tag,lab) in enumerate(slides,1):
    bg=f'<div class="bg" style="background-image:url(\'file://{S}/{f}\');background-position:50% {y}%"></div><div class="sh"></div>'
    if tag=="cover":
      body=bg.replace('class="sh"','class="sh" style="height:700px;background:linear-gradient(to bottom,rgba(11,8,6,0),rgba(11,8,6,.82) 60%,rgba(11,8,6,.92))"')+'<div class="cv"><div class="k">DéjàVu · 09:00 → late</div><div class="t">From 9<br><i>to late.</i></div><div class="s">One day, ten moments →</div></div>'
    else:
      extra='<div class="pg">Reserve on WhatsApp</div>' if i==len(slides) else ''
      body=bg+f'<div class="lab"><b>{tag}</b>{lab}</div>'+extra
    open(f"{O}/_s.html","w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"); pg.goto(f"file://{O}/_s.html"); pg.wait_for_timeout(700)
    pg.screenshot(path=f"{O}/DAY{i:02d}.jpg",type="jpeg",quality=95)
  b.close()
print("ok")
