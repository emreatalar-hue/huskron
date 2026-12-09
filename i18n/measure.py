import json, math
from playwright.sync_api import sync_playwright
L=["en","es","fr","ar","ru","it","tr"]; out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for l in L:
        pg=b.new_page(viewport={"width":2400,"height":800})
        pg.goto(f"file:///home/claude/huskron/preview/{'' if l=='en' else l+'/'}index.html"); pg.wait_for_timeout(500)
        m=pg.evaluate("""()=>{const q=s=>document.querySelector(s);return {logo:q('.logo').getBoundingClientRect().width,nav:q('nav ul').scrollWidth,tools:q('.tools').getBoundingClientRect().width,btn:q('.tools .btn').getBoundingClientRect().width}}""")
        gaps=14*3+20
        full=m['logo']+m['nav']+m['tools']+gaps
        nobtn=full-m['btn']-10
        out[l]={"bp_btn":math.ceil(full/0.9)+8,"bp_wrap":math.ceil(nobtn/0.9)+8}
    b.close()
json.dump(out,open("header_bp.json","w"),indent=1); print(json.dumps(out))
