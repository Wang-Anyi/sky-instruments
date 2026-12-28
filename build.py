import os, subprocess
ROOT='/root/workspace/sky-instruments'
subprocess.run(['python3',ROOT+'/build_samples.py'],check=True)
html=open(ROOT+'/index.html').read()
samples=open(ROOT+'/samples.js').read()
single=html.replace('<script src="samples.js"></script>','<script>\n'+samples+'</script>')
open(ROOT+'/all.html','w').write(single)
print('all.html bytes',len(single))
