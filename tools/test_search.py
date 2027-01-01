"""Probe the optional UI search bridge with real topic and stack queries."""
import json,sys,subprocess
from pathlib import Path
script=Path(__file__).resolve().parents[1]/'apex-studio/scripts/bridge.py'
domains=dict(style='minimal',color='restaurant',chart='trend',landing='hero',product='dashboard',ux='contrast',typography='serif',icons='home',gsap='scroll',react='render',web='focus')
domains['google-fonts']='sans'
stacks={k:'component' for k in 'react nextjs vue svelte astro swiftui react-native flutter nuxtjs nuxt-ui html-tailwind shadcn jetpack-compose threejs angular laravel javafx wpf winui avalonia uno uwp pyside6-qss'.split()}
stacks.update(threejs='light',flutter='widget',swiftui='view',laravel='route')
failed=[]
for option,queries in [('--domain',domains),('--stack',stacks)]:
 for key,query in queries.items():
  output=subprocess.check_output([sys.executable,script,'design',query,option,key,'--toolkit',sys.argv[1]])
  data=json.loads(output)
  if not data['results'] or data[option[2:]]!=key or data['count']!=len(data['results']):
   failed.append((key,query,data.get('suggestions')))
print(len(domains)+len(stacks),'queries. Failures',failed)
sys.exit(bool(failed))
