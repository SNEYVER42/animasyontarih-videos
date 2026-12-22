import numpy as np,cv2

N,R=720,2700.0  # hücre, yarı genişlik (birim ~12 m)
EU=[(26.17,40.045),(26.20,40.06),(26.28,40.09),(26.335,40.115),(26.372,40.143),(26.36,40.18),(26.40,40.21),(26.47,40.25),(26.6,40.33),(26.75,40.42),(26.8,40.7),(26.4,40.6),(26.33,40.36),(26.22,40.31),(26.27,40.24),(26.215,40.14)]
AS=[(26.20,40.005),(26.26,39.998),(26.32,40.03),(26.375,40.075),(26.405,40.13),(26.402,40.16),(26.415,40.195),(26.5,40.225),(26.65,40.3),(26.8,40.36),(27,40),(26.9,39.5),(26.1,39.5),(26.15,39.8),(26.155,39.93)]
def cr(p,k=10):
    n=len(p);o=[]
    for i in range(n):
        a,b,c,d=[np.array(p[(i+j)%n]) for j in(-1,0,1,2)]
        for t in np.linspace(0,1,k,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
m=np.zeros((N,N),np.uint8)
for p in(EU,AS):
    q=cr(p);x=(q[:,0]-26.38)*.764*9250;z=-(q[:,1]-40.148)*9250
    cv2.fillPoly(m,[np.int32(np.stack([(x+R)/(2*R)*N,(z+R)/(2*R)*N],1)*16)],1,shift=4)
c=2*R/N;di=cv2.distanceTransform(m,cv2.DIST_L2,5)*c;do=cv2.distanceTransform(1-m,cv2.DIST_L2,5)*c
r=np.random.default_rng(4);f=np.zeros((N,N))
for k,a in((5,1),(11,.55),(24,.3),(55,.15),(120,.07)): f+=a*cv2.resize(r.random((k,k)),(N,N),interpolation=cv2.INTER_CUBIC)
f=(f-f.min())/(f.max()-f.min())
h=np.where(m>0,2+95*(1-np.exp(-di/330))*(.12+f**1.6*1.25)+np.minimum(di*.05,3),-np.minimum(26,do*.22)-.8)
h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.0);h.astype('<f4').tofile('h.bin');print(h.min(),h.max())
