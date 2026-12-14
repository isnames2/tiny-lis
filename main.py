from bisect import*
import os
g=os.getenv
I=g('MAKEFUN_INPUT_DIR')or'/input'
O=g('MAKEFUN_OUTPUT_DIR')or'/output'
n=os.listdir(I)[0]
a=[*map(int,open(I+'/'+n).read().split())]
p=1;o=[]
while p<len(a):
 m=a[p];p+=1;v=[]
 for x in a[p:p+m]:
  i=bisect_left(v,x);v[i:i+1]=[x]
 p+=m;o.append(str(len(v)))
open(O+'/'+n[:-2]+'out','w').write('\n'.join(o))
