import os
from playwright.sync_api import sync_playwright
S="/home/claude/dv/prod/carousel_dark/src"; O="/home/claude/dv/prod/carousel_dark"
slides=[
 ("Close-up_macro_food_photographs_f5146333_2K.jpg",50,"cover",None),
 ("Grilled_sea_bass_on_plate_71774e37_2K.jpg",55,"02","Whole grilled sea bass"),
 ("Persian_jewelled_rice_on_platter_8e879eb6_2K.jpg",50,"03","Jewelled rice"),
 ("Persian_kashk_bademjan_dish_76955f91_2K.jpg",50,"04","Kashk bademjan"),
 ("burrata.jpg",60,"05","Burrata, pomegranate &amp; pistachio"),
 ("Koobideh_kebab_on_charcoal_grill_510be515_2K.jpg",50,"06","Koobideh over charcoal"),
 ("Saffron_threads_in_hot_water_4c898183_2K.jpg",50,"07","Saffron, steeped"),
 ("Spoon_cutting_saffron_milk_cake_273ee011_2K.jpg",50,"08","Saffron milk cake"),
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
      body=bg.replace('class="sh"','class="sh" style="height:700px;background:linear-gradient(to bottom,rgba(11,8,6,0),rgba(11,8,6,.82) 60%,rgba(11,8,6,.92))"')+'<div class="cv"><div class="k">DéjàVu · Eight plates</div><div class="t">The table,<br><i>after dark.</i></div><div class="s">Swipe slowly →</div></div>'
    else:
      extra='<div class="pg">Reserve on WhatsApp</div>' if i==len(slides) else ''
      body=bg+f'<div class="lab"><b>{tag}</b>{lab}</div>'+extra
    open(f"{O}/_s.html","w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"); pg.goto(f"file://{O}/_s.html"); pg.wait_for_timeout(700)
    pg.screenshot(path=f"{O}/AD{i:02d}.jpg",type="jpeg",quality=95)
  b.close()
print("ok")
