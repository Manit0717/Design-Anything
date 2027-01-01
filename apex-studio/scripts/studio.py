"""Calculate design constraints before implementing a responsive 3D scene."""
import argparse,math,re
def luminance(value):
 if not re.fullmatch('#?[a-fA-F0-9]{6}',value): raise ValueError('Expected six hex digits')
 rgb=bytes.fromhex(value.lstrip('#'))
 def linear(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
 return sum(linear(c/255)*w for c,w in zip(rgb,(.2126,.7152,.0722)))
def ratio(a,b):
 lo,hi=sorted(map(luminance,(a,b)))
 return (hi+.05)/(lo+.05)
def camera(radius,width,height,fov):
 if min(radius,width,height)<=0 or not 0<fov<180:raise ValueError('Check dimensions and vertical field of view')
 angle=math.radians(fov)/2
 return radius/math.sin(min(angle,math.atan(math.tan(angle)*width/height)))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--colors',nargs=2,metavar=('TEXT','BACKGROUND'))
 p.add_argument('--fit',type=float,nargs=4,metavar=('RADIUS','WIDTH','HEIGHT','FOV'))
 a=p.parse_args()
 if a.colors:
  r=ratio(*a.colors)
  print(f'Contrast {r:.3f} to 1. Normal text AA {r>=4.5}. Large text AA {r>=3}.')
 if a.fit: print('Minimum camera distance',round(camera(*a.fit),4))
 if not (a.fit or a.colors):p.print_help()
