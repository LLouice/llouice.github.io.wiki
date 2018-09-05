# coding: utf-8
import os


os.chdir('I:\Projects\Work\wiki')
ds = [d for d in os.listdir() if os.path.isdir(d) and not d.startswith('.')]
D = 'I:\Projects\Work\wiki'

with open(os.path.join(D, 'index.md'), 'w+') as f:
    for d in ds:
        f.write('## ' + d + '\r\n')
        md = ['- [' + md[:-3] + ']' +
              '(' + md[:-3] + ')' for md in os.listdir(os.path.join(D, d))]
        for m in md:
            f.write(m)
            f.write('\n')
        f.write('\r\n')

    print("write success!")
