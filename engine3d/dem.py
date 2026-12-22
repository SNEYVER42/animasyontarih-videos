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
def temizle(h,c):  # c = hücre metresi. Kıyıdaki sahte ince şeritler (veri çınlaması; genişliği 'kiyi' m), iskeleler ve benek sular silinir; deniz düz 0. 'esik': deniz altındaki ovalar (Hollanda) kara sayılsın
    k=min(11,int(round(J.get('kiyi',220)/c)));kara=ilk=(h>J.get('esik',0)).astype(np.uint8)
    if k>=2: kara=cv2.morphologyEx(kara,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*(k//2)+1,)*2))
    def at_(m,alan): _,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=8);return m*(st[l,4]>=alan).astype(np.uint8)
    kara=at_(kara,max(12,3*k*k));kara=1-at_(1-kara,150)
    bos=cv2.dilate(kara*(1-ilk),np.ones((5,5),np.uint8))*kara;ok=(kara*(1-bos)).astype(np.float32);b=lambda a:cv2.GaussianBlur(a,(0,0),6)  # karada kalan veri deliği çukur olmasın: komşudan doldur
    return np.where(kara==1,np.maximum(np.where(bos==1,b(h*ok)/np.maximum(b(ok),1e-3),h),1),0).astype(np.float32)
hd,hgd=ornek(ND,R),ornek(NGD,RG);hd,hgd=temizle(hd,2*R/ND),temizle(hgd,2*RG/NGD);hg=cv2.resize(hgd,(NG,NG),interpolation=cv2.INTER_AREA);xs=(np.arange(N)+.5)/N*2*R-R;LON=lon+xs/mlon;LAT=lat-xs/mlat
h=cv2.resize(hd,(N,N),interpolation=cv2.INTER_AREA).astype(np.float32);w=(h<=0).astype(np.uint8);wd=(hd<=0).astype(np.float32)
for gx,gy in J.get('goller',[]):  # göl: [boylam, enlem] noktasından düz yüzey taşması
    m=np.zeros((N+2,N+2),np.uint8);p=(int(np.abs(LON-gx).argmin()),int(np.abs(LAT-gy).argmin()));cv2.floodFill(h.copy(),m,p,0,.8,.8,4|cv2.FLOODFILL_FIXED_RANGE|cv2.FLOODFILL_MASK_ONLY|(1<<8));m=m[1:-1,1:-1];print('göl hücre',int(m.sum()),'kot',float(h[p[1],p[0]]),'km2',round(int(m.sum())*(2*R/N/1000)**2))
    assert m.mean()<.4,'göl taştı';w|=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
wd=np.maximum(wd,cv2.resize(((w==1)&(h>0)).astype(np.float32),(ND,ND),interpolation=cv2.INTER_LINEAR))  # göller
def yaz(a,ad): a.astype('<f4').tofile(ad)
def cevre(n):  # kaba çevrenin iç kareye düşen parçası, n x n
    u=(((np.arange(n)+.5)/n*2*R-R)+RG)/(2*RG)*NG-.5;u=u.astype(np.float32);return cv2.remap(hg,np.repeat(u[None],n,0),np.repeat(u[:,None],n,1),cv2.INTER_LINEAR)
wgd=(hgd<=0).astype(np.float32);
k=np.abs((np.arange(N)+.5)/N*2-1);k=np.clip((np.maximum(k[None],k[:,None])-.93)/.06,0,1).astype(np.float32);h=h*(1-k)+cevre(N)*k  # dikiş yeri kapansın
h=cv2.GaussianBlur(h,(0,0),.8);yaz(h,'h.bin');yaz(cv2.GaussianBlur(hd,(0,0),.9),'hd.bin');yaz(cv2.GaussianBlur(wd,(0,0),1.1),'wd.bin');yaz(hg,'hg.bin');yaz(cv2.GaussianBlur(hgd,(0,0),.7),'hgd.bin');yaz(cv2.GaussianBlur(wgd,(0,0),.9),'wgd.bin')
def deniz_yolu(nokta):  # rota "deniz": noktalar en yakın açık suya çekilir, aralarında karaya değmeyen, kıyıdan uzak yol bulunur
    import heapq
    M=450;su=(cv2.resize(wd,(M,M),interpolation=cv2.INTER_AREA)>.6).astype(np.uint8);d=cv2.distanceTransform(su,cv2.DIST_L2,5);iy,ix=np.nonzero(d>=min(2.,d.max()*.5))
    ij=lambda p:(((LAT0-p[1])*mlat+R)/(2*R)*M-.5,((p[0]-lon)*mlon+R)/(2*R)*M-.5)
    def yapis(p): i,j=ij(p);k=((iy-i)**2+(ix-j)**2).argmin();return int(iy[k]),int(ix[k])
    P=[yapis(p) for p in nokta];yol=[P[0]];mal=(1+(5/(d+.3))**2)*su+1e6*(1-su)
    for a,b in zip(P,P[1:]):
        if a==b: continue
        en={a:0.};ged={};q=[(0.,a)]
        while q:
            m,u=heapq.heappop(q)
            if u==b: break
            if m>en[u]: continue
            for di in(-1,0,1):
                for dj in(-1,0,1):
                    v=(u[0]+di,u[1]+dj)
                    if (di or dj) and 0<=v[0]<M and 0<=v[1]<M:
                        y=m+math.hypot(di,dj)*mal[v]
                        if y<en.get(v,1e18): en[v]=y;ged[v]=u;heapq.heappush(q,(y,v))
        k=[b]
        while k[-1]!=a: k.append(ged[k[-1]])
        yol+=k[::-1][1:]
    A=np.array(yol,float)
    for _ in range(3):  # yumuşat, karaya taşan yumuşatmayı geri al
        B=A.copy();w5=np.ones(9)/9
        for e in(0,1): B[:,e]=np.convolve(np.pad(A[:,e],4,'edge'),w5,'valid')
        B[0],B[-1]=A[0],A[-1];ii=np.clip(B.round().astype(int),0,M-1);A=np.where((d[ii[:,0],ii[:,1]]>=1)[:,None],B,A)
    A=A[np.unique(np.linspace(0,len(A)-1,min(len(A),40)).round().astype(int))];ii=A.round().astype(int);print('deniz yolu',len(yol),'kare, karada',int((su[ii[:,0],ii[:,1]]==0).sum()))
    return [[round(lon+((j+.5)/M*2*R-R)/mlon,5),round(LAT0-((i+.5)/M*2*R-R)/mlat,5)] for i,j in A]
LAT0=lat
for r_ in J.get('rota',[]):
    if r_.get('deniz'): r_['nokta']=deniz_yolu(r_['nokta'])
json.dump({**J,'N':N,'ND':ND,'NG':NG,'NGD':NGD,'R':R,'RG':RG,'mlon':mlon,'mlat':mlat,'min':float(h.min()),'max':float(h.max())},open('meta.json','w'),ensure_ascii=False);print('yükseklik',h.min(),h.max(),'su %',round(100*w.mean(),1))
