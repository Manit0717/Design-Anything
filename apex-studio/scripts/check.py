"""Run with Python, Playwright and Chromium. Use only on a trusted local project."""
import sys,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
demo=len(sys.argv)==1
url=(Path(__file__).resolve().parents[1]/'example.html').as_uri() if demo else sys.argv[1]
if Path(url).is_file():url=Path(url).resolve().as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'))
 for w,h in [(360,800),(768,1024),(1440,900),(844,390)]:
  p=b.new_page(viewport=dict(width=w,height=h),reduced_motion='reduce' if w<800 else 'no-preference')
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  if demo:
   p.set_content(Path(__file__).resolve().parents[1].joinpath('example.html').read_text())
   response=None
  else:response=p.goto(url)
  assert not response or response.ok, url
  p.evaluate('document.fonts.ready')
  assert p.title() and p.locator('h1').count() and p.locator('html').get_attribute('lang'), 'missing title, h1 or lang'
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
  assert not p.locator('img:not([alt])').count(),'missing alt'
  if demo:
   c=p.locator('canvas')
   before=c.screenshot()
   p.keyboard.press('Tab')
   p.keyboard.press('End')
   assert p.locator('output').inner_text()=='360°'
   p.keyboard.press('Home')
   for _ in range(6):p.keyboard.press('PageUp')
   assert c.screenshot()!=before
  assert not errors,errors
  print(w,h,'passed')
  p.close()
 b.close()
