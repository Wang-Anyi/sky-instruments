import urllib.request, os, time, concurrent.futures, sys
BASE='/root/workspace/sky-instruments/samples'
HOSTS=[
 'https://fastly.jsdelivr.net/gh/Specy/genshin-music@main/src/lib/games/sky/instruments/',
 'https://gcore.jsdelivr.net/gh/Specy/genshin-music@main/src/lib/games/sky/instruments/',
 'https://github.com/Specy/genshin-music/raw/main/src/lib/games/sky/instruments/',
 'https://cdn.jsdelivr.net/gh/Specy/genshin-music@main/src/lib/games/sky/instruments/',
]
INSTRUMENTS={
 'Piano':15,'GrandPiano':15,'WinterPiano':15,'Harp':15,'Guitar':15,'LightGuitar':15,
 'ToyUkulele':15,'Pipa':15,'Flute':15,'TransverseFlute':15,'Ocarina':15,'Panflute':15,
 'MantaOcarina':15,'Saxophone':15,'Harmonica':15,'Trumpet':15,'Horn':15,'Violin':15,
 'Cello':15,'Contrabass':15,'Kalimba':15,'Xylophone':15,
 'HandPan':8,'TriumphHandPan':8,'Drum':8,'DunDun':8,'Bells':8,'SmallBell':8,'KrillHorn':8,
 'FortuneDrum':4,'Cymbals':4
}
def dl(item):
 inst,i=item
 out=os.path.join(BASE,inst); os.makedirs(out,exist_ok=True)
 p=os.path.join(out,f'{i}.mp3')
 if os.path.exists(p) and os.path.getsize(p)>1000: return (inst,i,True)
 for a in range(8):
  try:
   req=urllib.request.Request(HOSTS[a%len(HOSTS)]+f'{inst}/{i}.mp3',headers={'User-Agent':'Mozilla/5.0'})
   d=urllib.request.urlopen(req,timeout=45).read()
   if len(d)>1000:
    open(p,'wb').write(d); return (inst,i,True)
  except Exception: pass
  time.sleep(0.5)
 return (inst,i,False)
if __name__=='__main__':
 # 每个乐器至少取 0 和 7 两个锚点（相差一个八度），其余按已有文件保留
 items=[(inst,i) for inst,n in INSTRUMENTS.items() for i in (0,7) if i<n]
 print('anchors',len(items),flush=True)
 t0=time.time(); fails=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
  for inst,i,ok in ex.map(dl,items):
   if not ok: fails.append((inst,i))
   print('got',inst,i,ok,'fails',len(fails),'sec',round(time.time()-t0,1),flush=True)
 print('DONE fails',fails,flush=True)
