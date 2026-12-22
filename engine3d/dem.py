"""Gerçek yükseklik verisi (AWS Terrain Tiles, terrarium) -> h.bin (metre, N*N float32) + w.bin (su maskesi) + meta.json
Kullanım: dem.py is.json  | sahte veriyle yerel deneme: dem.py is.json --sahte"""
import json,math,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
import cv2,numpy as np
J=json.load(open(sys.argv[1]));N=J.get('izgara',900);lon,lat=J['merkez'];km=J['km']
R=km*500;mlat=111320.;mlon=mlat*math.cos(math.radians(lat))
xs=(np.arange(N)+.5)/N*2*R-R;LON=lon+xs/mlon;LAT=lat-xs/mlat
if '--sahte' in sys.argv:
    r=np.random.default_rng(1);h=sum(a*cv2.resize(r.random((k,k)),(N,N),interpolation=cv2.INTER_CUBIC) for k,a in((5,1600),(14,700),(40,260)))+500
else:
    z=min(13,max(5,round(math.log2(40075016*math.cos(math.radians(lat))/256*N/(2*R)))));n=2**z*256
    X=(LON+180)/360*n;Y=(1-np.arcsinh(np.tan(np.radians(LAT)))/math.pi)/2*n
    x0,x1,y0,y1=int(X.min()//256),int(X.max()//256)+1,int(Y.min()//256),int(Y.max()//256)+1
    def al(q):
        x,y=q
        for d in range(4):
            try: return q,cv2.imdecode(np.frombuffer(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=30).read(),np.uint8),1).astype(np.float32)
            except Exception as e:
                if d==3: raise
    M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32);Q=[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
    for (x,y),b in ThreadPoolExecutor(12).map(al,Q): M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=b[...,2]*256+b[...,1]+b[...,0]/256-32768
    h=cv2.remap(M,np.repeat((X-x0*256)[None],N,0).astype(np.float32),np.repeat((Y-y0*256)[:,None],N,1).astype(np.float32),cv2.INTER_LINEAR);print('zum',z,'karo',len(Q))
h=h.astype(np.float32);w=(h<=0).astype(np.uint8)
for gx,gy in J.get('goller',[]):  # göl: [boylam, enlem] noktasından düz yüzey taşması
    m=np.zeros((N+2,N+2),np.uint8);p=(int(np.abs(LON-gx).argmin()),int(np.abs(LAT-gy).argmin()));cv2.floodFill(h.copy(),m,p,0,.35,.35,4|cv2.FLOODFILL_MASK_ONLY|(1<<8));m=m[1:-1,1:-1];print('göl hücre',int(m.sum()),'kot',float(h[p[1],p[0]]))
    assert m.mean()<.4,'göl taştı';w|=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
h[h<-30]=-30;h=cv2.GaussianBlur(h,(0,0),.8)
h.astype('<f4').tofile('h.bin');cv2.GaussianBlur(w.astype(np.float32),(0,0),1.1).astype('<f4').tofile('w.bin')
json.dump({**J,'N':N,'R':R,'mlon':mlon,'mlat':mlat,'min':float(h.min()),'max':float(h.max())},open('meta.json','w'),ensure_ascii=False);print('yükseklik',h.min(),h.max(),'su %',round(100*w.mean(),1))
