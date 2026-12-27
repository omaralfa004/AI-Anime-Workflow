import cv2,numpy as np,re,cairosvg
b=cv2.imread('/mnt/user-data/uploads/Pichaq AI Anime Sample/Thumbnail/thumb_base_v2.jpeg');H,W=b.shape[:2];print(W,H)
t=open('/mnt/user-data/uploads/Pichaq AI Anime Sample/Title Card/pichaq_logo_color.svg').read()
let=re.search(r'<g id="letters".*?</g>',t,re.S).group(0).replace('#EDE6D6','#fff')
kn=re.sub(r'fill="#[0-9A-Fa-f]{6}"','fill="#fff"',re.search(r'<g id="pichaq">.*?<g fill="#D6D0C4">',t,re.S).group(0).replace('<g fill="#D6D0C4">',''))
def ren(px,py,S):
    p=cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><g transform="translate({px},{py}) scale({S})">{let+kn}</g></svg>'.encode());return cv2.imdecode(np.frombuffer(p,np.uint8),-1)[...,3].astype(np.float32)/255
def make(S,top,name):
    A=ren(0,0,S);ys,xs=np.where(A>.5);A=ren(W/2-(xs.min()+xs.max())/2,top-ys.min(),S)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);o=b.astype(np.float32)
    o*=(1-.3*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.8,0,1))[...,None]
    lum=o.max(2)/255;w=np.exp(-(((xx-1290)/480)**2+((yy-640)/260)**2))*np.clip((lum-.13)/.2,0,1)*(yy<850)
    o+=cv2.GaussianBlur(w,(0,0),5)[...,None]*np.array([22,62,105],np.float32)
    o*=(1-.6*cv2.GaussianBlur(np.roll(A,8,0),(0,0),14))[...,None]*(1-.35*cv2.GaussianBlur(A,(0,0),50))[...,None]
    o=o*(1-A[...,None])+np.array([255,253,250],np.float32)*A[...,None]
    o=np.clip(o,0,255).astype(np.uint8);cv2.imwrite(name,cv2.resize(o,(1920,1080),interpolation=cv2.INTER_AREA),[1,93]);return o
o=make(1.04,42,'Pichaq_YouTube_Thumbnail.jpg')
s=np.zeros((720,1640,3),np.uint8);R=lambda w,h:cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
s[:,:1280]=R(1280,720);s[20:209,1292:1628]=R(336,189);s[240:335,1292:1460]=R(168,95);cv2.imwrite('prev.png',s)
