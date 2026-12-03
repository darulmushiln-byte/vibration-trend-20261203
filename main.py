import json,os
m=lambda a,n=1,d=2:sorted(a)[len(a)*n//d]
def C(t,v):
 s=sorted(v);n=len(s);h=0
 i=max(range(2,n-4),key=lambda i:s[i+1]/s[i]*(s[i//2]<.35*s[(i+1+n)//2]),default=-1)
 if i>1 and s[i+1]/s[i]>1.5:h=(s[i]*s[i+1])**.5
 T=[x for x,y in zip(t,v)if y>h];V=[y for x,y in zip(t,v)if y>h];N=len(V)
 if N<15 or T[-1]-T[0]<14:return"insufficient_data",None
 k=0;p=0
 for j in range(7,N-6):
  r=m(V[max(0,j-25):j],3,5);o=m(V[j:j+7])
  if o>1.12*r and T[-1]-T[j]>=14 and T[j-1]-T[0]>=10:
   x=m(V[j+7:j+14])if j+14<=N else o
   if x>1.12*r or max(V[j:j+14])>1.3*r:k=j;p=r;break
 if not k:
  b=m(V[:N-8]);c=next((i for i,x in enumerate(V[::-1])if x<=1.12*b),N)
  if 2<=c<=5:
   f=N-c
   if T[-1]-(T[f-1]+T[f])/2<7:
    d=m(V[f:])
    if not any(m(V[j:j+7])>.85*d for j in range(f-6)):return"insufficient_data",None
  return"no_change",None
 z=T[k]
 Q=V[k:];R=Q[7:] or Q;L=len(R);a=m(R[:L//4 or 1]);b=m(R[-(L//4 or 1):]);r=b>1.25*a or b>1.5*p and b>1.15*a
 y=max(m(V[j:j+3])for j in range(k,N-2))
 L2=m(V[-7:])
 if L2<.75*y and L2<1.6*p and y>1.8*p and m(V[-5:])<=.8*y:return"spike_recovery",z
 if L2>1.12*p:return"sustained_rise"if r else"step_stable",z
 return"no_change",None
I=os.getenv("MAKEFUN_INPUT_DIR","/input");O=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 d=json.load(open(I+"/"+f));l,o=C(d["timestamps"],d["values"])
 open(O+"/"+f[:-3]+".out","w").write(json.dumps({"label":l,"onset_time":o})+"\n")
