"""Gerçek yükseklik verisi (AWS Terrain Tiles, terrarium) -> h.bin (geometri), hd/wd.bin (ince doku: yükseklik, su), hg/hgd/wgd.bin (ufka kadar çevre) + meta.json
Kullanım: dem.py is.json  | sahte veriyle yerel deneme: dem.py is.json --sahte"""
import json,math,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
import cv2,numpy as np
J=json.load(open(sys.argv[1]));N=J.get('izgara',900);lon,lat=J['merkez'];km=J['km']
R=km*500;mlat=111320.;mlon=mlat*math.cos(math.radians(lat))
ND=min(J.get('detay',3*N),3000);NG=600;NGD=2000;RG=4*R  # ND: ince doku; NG geometri + NGD doku, RG yarıçaplı çevre: ufka kadar (kenar görünmesin)
def al(q):
    z,x,y=q
    for d in range(4):
        try: return q,cv2.imdecode(np.frombuffer(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x%2**z}/{y}.png',timeout=30).read(),np.uint8),1).astype(np.float32)
        except Exception as e:
            if d==3: raise
def ornek(N,R):  # merkez etrafında 2R x 2R metre, N x N yükseklik
    xs=(np.arange(N)+.5)/N*2*R-R;LON=lon+xs/mlon;LAT=np.clip(lat-xs/mlat,-84,84)
    if '--sahte' in sys.argv:
        X,Y=np.meshgrid(xs/1000,xs/1000);r=np.random.default_rng(1);h=np.zeros((N,N),np.float32)
        for L,a in((300,900),(110,500),(38,260),(13,110),(5,45)):
            for _ in range(4): f,q=r.random(2)*6.28;h+=a/2*np.sin((X*math.cos(f)+Y*math.sin(f))*6.28/L+q)
        return h.astype(np.float32)
    z=min(13,max(3,round(math.log2(40075016*math.cos(math.radians(lat))/256*N/(2*R)))));n=2**z*256
    X=(LON+180)/360*n;Y=(1-np.arcsinh(np.tan(np.radians(LAT)))/math.pi)/2*n
    x0,x1,y0,y1=int(X.min()//256),int(X.max()//256)+1,max(0,int(Y.min()//256)),min(2**z-1,int(Y.max()//256)+1)
    M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32);Q=[(z,x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
    for (_,x,y),b in ThreadPoolExecutor(12).map(al,Q): M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=b[...,2]*256+b[...,1]+b[...,0]/256-32768
    print('zum',z,'karo',len(Q));return cv2.remap(M,np.repeat((X-x0*256)[None],N,0).astype(np.float32),np.repeat((Y-y0*256)[:,None],N,1).astype(np.float32),cv2.INTER_LINEAR)
hd,hgd=ornek(ND,R),ornek(NGD,RG);hg=cv2.resize(hgd,(NG,NG),interpolation=cv2.INTER_AREA);xs=(np.arange(N)+.5)/N*2*R-R;LON=lon+xs/mlon;LAT=lat-xs/mlat
h=cv2.resize(hd,(N,N),interpolation=cv2.INTER_AREA).astype(np.float32);w=(h<=0).astype(np.uint8);wd=(hd<=0).astype(np.float32)
for gx,gy in J.get('goller',[]):  # göl: [boylam, enlem] noktasından düz yüzey taşması
    m=np.zeros((N+2,N+2),np.uint8);p=(int(np.abs(LON-gx).argmin()),int(np.abs(LAT-gy).argmin()));cv2.floodFill(h.copy(),m,p,0,.35,.35,4|cv2.FLOODFILL_MASK_ONLY|(1<<8));m=m[1:-1,1:-1];print('göl hücre',int(m.sum()),'kot',float(h[p[1],p[0]]))
    assert m.mean()<.4,'göl taştı';w|=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
wd=np.maximum(wd,cv2.resize(((w==1)&(h>0)).astype(np.float32),(ND,ND),interpolation=cv2.INTER_LINEAR))  # göller
def yaz(a,ad): a.astype('<f4').tofile(ad)
def cevre(n):  # kaba çevrenin iç kareye düşen parçası, n x n
    u=(((np.arange(n)+.5)/n*2*R-R)+RG)/(2*RG)*NG-.5;u=u.astype(np.float32);return cv2.remap(hg,np.repeat(u[None],n,0),np.repeat(u[:,None],n,1),cv2.INTER_LINEAR)
wgd=(hgd<=0).astype(np.float32);hg=np.maximum(hg,-30);hgd=np.maximum(hgd,-30);h=np.maximum(h,-30);hd=np.maximum(hd,-30)
k=np.abs((np.arange(N)+.5)/N*2-1);k=np.clip((np.maximum(k[None],k[:,None])-.93)/.06,0,1).astype(np.float32);h=h*(1-k)+cevre(N)*k  # dikiş yeri kapansın
h=cv2.GaussianBlur(h,(0,0),.8);yaz(h,'h.bin');yaz(cv2.GaussianBlur(hd,(0,0),.9),'hd.bin');yaz(cv2.GaussianBlur(wd,(0,0),1.1),'wd.bin');yaz(hg,'hg.bin');yaz(cv2.GaussianBlur(hgd,(0,0),.7),'hgd.bin');yaz(cv2.GaussianBlur(wgd,(0,0),.9),'wgd.bin')
json.dump({**J,'N':N,'ND':ND,'NG':NG,'NGD':NGD,'R':R,'RG':RG,'mlon':mlon,'mlat':mlat,'min':float(h.min()),'max':float(h.max())},open('meta.json','w'),ensure_ascii=False);print('yükseklik',h.min(),h.max(),'su %',round(100*w.mean(),1))
