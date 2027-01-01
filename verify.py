from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil,base64
with sync_playwright() as api:
 browser=api.chromium.launch(executable_path=shutil.which('chromium'),args=['--enable-unsafe-swiftshader'])
 p=browser.new_page(reduced_motion='reduce')
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.on('console',lambda m: print(m.text[:250]) if m.type=='error' else None)
 for w,h,name in [(1440,900,'desktop'),(390,844,'mobile')]:
  p.set_viewport_size(dict(width=w,height=h))
  for slug,label in [('before/','before'),('','after')]:
   p.goto('http://127.0.0.1:8456/'+slug)
   p.wait_for_timeout(450)
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   p.screenshot(path=f'images/{label}-{name}.png',full_page=True)
   if slug:
    p.click('button');assert p.inner_text('h2')=='Knot'
    continue
   assert p.inner_text('#play').endswith('Play')
   for i in range(3):
    for j in range(3):
     p.locator('.sw').nth(j).click()
     if w==1440:
      data=p.evaluate('canvas.toDataURL()')
      Path(f'images/form{i}-{j}.png').write_bytes(base64.b64decode(data.split(',')[1]))
    p.click('nav button:last-child')
   p.click('#compare')
   p.wait_for_function('Array.from(document.images).every(x=>x.naturalWidth>0)')
   p.screenshot(path=f'images/compare-{name}.png')
   p.keyboard.press('Escape')
   assert p.evaluate("document.activeElement.id==='compare'")
   p.click('#compare')
   p.get_by_role('dialog').get_by_role('button',name='Copper').click()
   assert p.evaluate('tone===1')
   assert p.inner_text('#num')=='1'
   p.press('canvas','ArrowRight');assert p.evaluate('m.rotation.y>-.5')
   p.click('#play');assert p.evaluate('playing')
   p.click('#reset');assert p.evaluate('tone===0&&!playing')
 assert not errors,errors
 print('passed')
 p.set_viewport_size(dict(width=800,height=590))
 p.wait_for_timeout(300)
 from PIL import Image
 import io
 frames=[]
 for n in range(24):
  data=p.evaluate('n=>{m.rotation.y=-.55+n*.055;update();return canvas.toDataURL()}',n)
  im=Image.open(io.BytesIO(base64.b64decode(data.split(',')[1])))
  bg=Image.new('RGB',im.size,'#f6f5ef');bg.paste(im,mask=im.getchannel('A'))
  frames.append(bg)
 frames[0].save('images/turn.gif',save_all=True,append_images=frames[1:]+frames[-2:0:-1],duration=80,loop=0)

 p.route('**/three.min.js',lambda route:route.abort())
 p.goto('http://127.0.0.1:8456/')
 p.click('nav button:last-child')
 p.click('[aria-label=Cobalt]')
 p.wait_for_function("document.querySelector('figure img').naturalWidth>0")
 assert p.locator('figure img').get_attribute('alt')=='Silk Knot in Cobalt'
 assert not errors,errors
 print('Fallback passed')
