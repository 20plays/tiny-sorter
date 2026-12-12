import os
e=os.environ.get
i=e('MAKEFUN_INPUT_DIR','/input')+'/'
o=e('MAKEFUN_OUTPUT_DIR','/output')+'/'
f=os.listdir(i)[0]
a=open(i+f,'rb').read().split(b'\n')
a[-1:]==[b'']and a.pop()
a.sort()
open(o+f[:-2]+'out','wb').write(b'\n'.join(a+[b'']))
