import sys,json,tempfile,subprocess,unittest,shutil,math
from pathlib import Path
from graphlib import CycleError
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'apex-studio/scripts'))
import engine as e

class Tests(unittest.TestCase):
 def setUp(self):
  self.b=json.loads((root/'apex-studio/brief.json').read_text())
 def test_tasks(self):
  self.assertEqual(e.sequence(self.b['tasks'])[1],['copy','model'])
 def test_unknown_task(self):
  self.assertRaises(ValueError,e.sequence,{'page':['unknown']})
 def test_cycle(self):
  self.assertRaises(CycleError,e.sequence,{'a':['b'],'b':['a']})
 def test_consumers(self):
  self.assertEqual(e.closure(self.b['tasks'],'model'),['page','review'])
 def test_alias(self):
  self.assertEqual(e.resolve(self.b['colors'])['surface'],'#f5f3eb')
 def test_alias_cycle(self):
  self.assertRaises(CycleError,e.resolve,{'a':'$b','b':'$a'})
 def test_invalid_css(self):
  self.assertRaises(ValueError,e.resolve,{'a':'red;body{}'})
 def test_palette(self):
  for bg in ['#000000','#777777','#ffffff','#3e335a']:
   for fg in ['#111111','#888888','#dddddd']:
    self.assertGreaterEqual(e.ratio(e.ensure(fg,bg),bg),4.5)
 def test_retain_color(self):
  self.assertEqual(e.ensure('#121212','#ffffff'),'#121212')
 def test_unreachable(self):
  self.assertRaises(ValueError,e.ensure,'#888888','#777777',10)
 def test_type(self):
  self.assertIn('5.00000vw',e.fluid(16,66,320,1320))
 def test_grid(self):
  self.assertEqual([e.columns(w,200,20) for w in (150,419,420,10000)],[1,1,2,12])
 def test_spring(self):
  for damping in (.5,1,1.5):
   self.assertAlmostEqual(e.spring(0,damping=damping),0)
   self.assertAlmostEqual(e.spring(10,damping=damping),1)
  self.assertGreater(e.spring(.3,damping=.35),1)
 def test_progress(self):
  self.assertEqual([e.progress(x,20,40) for x in (0,30,50)],[0,.5,1])
  self.assertRaises(ValueError,e.progress,2,3,3)
 def test_release(self):
  self.assertTrue(e.settle(40,100,100))
  self.assertFalse(e.settle(60,-100,100))
 def test_urls(self):
  self.assertEqual(e.inventory(['https://EXAMPLE.org#a','https://example.org/']),['https://example.org/'])
  self.assertRaises(ValueError,e.inventory,['file:///private'])
 def test_metrics(self):
  r=e.budget({'CLS':[0,.1,.1,.5],'INP':[300]})
  self.assertTrue(r['CLS']['pass'])
  self.assertFalse(r['INP']['pass'])
  self.assertIsNone(r['LCP']['pass'])
  self.assertRaises(ValueError,e.budget,{'CLS':[math.nan]})
 def test_escape(self):
  self.b['headline']='<script>invalid</script>'
  self.assertNotIn('<script>',e.compile_brief(self.b)[2])
 def test_camera(self):
  screens=e.compile_brief(self.b)[0]['screens']
  self.assertGreater(screens[0]['camera'],screens[-1]['camera'])
 def test_installed_browser(self):
  from playwright.sync_api import sync_playwright
  with tempfile.TemporaryDirectory() as td,sync_playwright() as app:
   subprocess.run([sys.executable,root/'tools/install.py',td],check=True)
   skill=Path(td)/'.agents/skills/apex-studio'
   dest=Path(td)/'public'
   cmd=[sys.executable,skill/'scripts/engine.py',skill/'brief.json',dest]
   subprocess.run(cmd,check=True)
   self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
   browser=app.chromium.launch(executable_path=shutil.which('chromium'))
   page=browser.new_page()
   for w,h in self.b['viewports']:
    page.set_viewport_size(dict(width=w,height=h))
    page.emulate_media(reduced_motion='reduce' if w==360 else 'no-preference')
    page.route('https://fixture.invalid/**',lambda route:route.fulfill(path=dest/route.request.url.split('/')[-1]))
    page.goto('https://fixture.invalid/index.html')
    self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    self.assertEqual(page.evaluate("getComputedStyle(document.querySelector('h1')).animationName"),'none' if w==360 else 'enter')
    page.get_by_role('link').click()
    page.keyboard.press('Tab')
    page.keyboard.press('Enter')
    self.assertTrue(page.locator('details').first.evaluate('el=>el.open'))
   browser.close()

if __name__=='__main__': unittest.main(verbosity=2)
