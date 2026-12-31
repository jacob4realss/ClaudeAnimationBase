"""CMYK starting points: nearest in-gamut build under CGATS TR 001 (SWOP), whole percents, limited ink."""
import sys,numpy as np; from PIL import Image,ImageCms
def lab(h):
    c=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]); c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    x=np.array([[.4360747,.3850649,.1430804],[.2225045,.7168786,.0606169],[.0139322,.0971045,.7141733]])@c/np.array([.96422,1,.82521]); f=np.where(x>216/24389,np.cbrt(x),(24389/27*x+16)/116); return np.array([116*f[1]-16,500*(f[0]-f[1]),200*(f[1]-f[2])])
t=ImageCms.buildTransform(ImageCms.getOpenProfile(sys.argv[1]),ImageCms.createProfile('LAB'),'CMYK','LAB',renderingIntent=1)
def to(a):
    im=Image.frombytes('CMYK',(len(a),1),np.round(a*2.55).astype('uint8').tobytes()); o=np.frombuffer(ImageCms.applyTransform(im,t).tobytes(),'uint8').reshape(-1,3).astype(float); o[:,1:]=np.where(o[:,1:]>127,o[:,1:]-256,o[:,1:]); o[:,0]/=2.55; return o
for n,h in [('Ink Black','#151716'),('Warm White','#F6F5F0'),('Muted Sage','#A8B9A3'),('Deep Sage','#4A5746'),('Stone','#DEDCD2')]:
    L=lab(h); best=None; c=None; st=10
    g=np.array(np.meshgrid(*[np.arange(0,101,10)]*4)).reshape(4,-1).T
    for st in (10,5,2,1):
        if c is not None: r=np.arange(-2,3)*st; g=np.clip(np.array(np.meshgrid(r,r,r,r)).reshape(4,-1).T+c,0,100)
        g=g[g.sum(1)<=280]; e=np.sqrt(((to(g.astype(float))-L)**2).sum(1)); c=g[np.argmin(e+g.sum(1)*.004)]
    print(n,h,c,'dE %.1f'%np.sqrt(((to(c[None].astype(float))-L)**2).sum()))
