import os, shutil, subprocess
ROOT='/root/workspace/sky-instruments'
subprocess.run(['python3',ROOT+'/build_samples.py'],check=True)
html=open(ROOT+'/index.html').read()
samples=open(ROOT+'/samples.js').read()
single=html.replace('<script src="samples.js"></script>','<script>\n'+samples+'</script>')
open('/sdcard/Download/DSH-Go/sky-instruments.html','w').write(single)
out_dir='/sdcard/Download/DSH-Go/sky-instruments'
os.makedirs(out_dir,exist_ok=True)
shutil.copy(ROOT+'/index.html',out_dir+'/index.html')
shutil.copy(ROOT+'/samples.js',out_dir+'/samples.js')
print('single-file bytes',len(single),'folder',out_dir)
