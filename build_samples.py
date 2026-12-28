import os, base64, json
BASE='/root/workspace/sky-instruments/samples'
MAXN={'Piano':15,'GrandPiano':15,'WinterPiano':15,'Harp':15,'Guitar':15,'LightGuitar':15,
 'ToyUkulele':15,'Pipa':15,'Flute':15,'TransverseFlute':15,'Ocarina':15,'Panflute':15,
 'MantaOcarina':15,'Saxophone':15,'Harmonica':15,'Trumpet':15,'Horn':15,'Violin':15,
 'Cello':15,'Contrabass':15,'Kalimba':15,'Xylophone':15,
 'HandPan':8,'TriumphHandPan':8,'Drum':8,'DunDun':8,'Bells':8,'SmallBell':8,'KrillHorn':8,
 'FortuneDrum':4,'Cymbals':4}
out={}
for inst,n in MAXN.items():
    d=os.path.join(BASE,inst)
    arr=[]
    for i in range(n):
        p=os.path.join(d,f'{i}.mp3')
        if os.path.exists(p) and os.path.getsize(p)>1000:
            arr.append('data:audio/mp3;base64,'+base64.b64encode(open(p,'rb').read()).decode())
        else:
            arr.append(None)
    if any(arr):
        out[inst]=arr
js='window.SKY_SAMPLES='+json.dumps(out,separators=(',',':'))+';\n'
open('/root/workspace/sky-instruments/samples.js','w').write(js)
print('instruments',len(out),'files',sum(1 for a in out.values() for x in a if x),'bytes',len(js))
