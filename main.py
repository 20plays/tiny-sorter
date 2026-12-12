import os

I = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
O = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
f = os.listdir(I)[0]
d = open(I + '/' + f, 'rb').read()
a = d.split(b'\n')
if a[-1:] == [b'']:
    a.pop()
a.sort()
open(O + '/' + f[:-3] + '.out', 'wb').write(b'\n'.join(a) + (b'\n' if a else b''))
