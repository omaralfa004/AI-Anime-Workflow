import soundfile as sf,torch,numpy as np
from transformers import ASTForAudioClassification as M,AutoFeatureExtractor as F
n='MIT/ast-finetuned-audioset-10-10-0.4593';f=F.from_pretrained(n);m=M.from_pretrained(n).eval();L=m.config.id2label
mi=[k for k,v in L.items() if v=='Music'][0]
for c in range(1,11):
    y,_=sf.read(f'w{c}.wav',dtype='float32');print('== clip',c,flush=True)
    for t in range(0,max(1,int(len(y)/16000)-2),4):
        s=y[t*16000:(t+5)*16000]; s=s/(abs(s).max()+1e-6)*.7
        with torch.no_grad(): p=torch.sigmoid(m(**f(s,sampling_rate=16000,return_tensors='pt')).logits)[0]
        print(f'  {t:>2}s music={p[mi]:.2f} |',', '.join(f'{L[int(i)]} {p[i]:.2f}' for i in p.topk(4).indices),flush=True)
