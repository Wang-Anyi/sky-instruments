import urllib.request, os, time, concurrent.futures, json, sys

BASE_DIR = '/root/workspace/sky-instruments/samples'
HOSTS = [
    'https://fastly.jsdelivr.net/gh/Specy/genshin-music@main/src/lib/games/sky/instruments/',
    'https://gcore.jsdelivr.net/gh/Specy/genshin-music@main/src/lib/games/sky/instruments/',
    'https://github.com/Specy/genshin-music/raw/main/src/lib/games/sky/instruments/',
    'https://cdn.jsdelivr.net/gh/Specy/genshin-music@main/src/lib/games/sky/instruments/',
]

INSTRUMENTS = {
    # 15-key
    'Piano': 15, 'GrandPiano': 15, 'WinterPiano': 15, 'Harp': 15,
    'Guitar': 15, 'LightGuitar': 15, 'ToyUkulele': 15, 'Pipa': 15,
    'Flute': 15, 'TransverseFlute': 15, 'Ocarina': 15, 'Panflute': 15,
    'MantaOcarina': 15, 'Saxophone': 15, 'Harmonica': 15, 'Trumpet': 15,
    'Horn': 15, 'Violin': 15, 'Cello': 15, 'Contrabass': 15,
    'Kalimba': 15, 'Xylophone': 15,
    # 8-key
    'HandPan': 8, 'TriumphHandPan': 8, 'Drum': 8, 'DunDun': 8,
    'Bells': 8, 'SmallBell': 8, 'KrillHorn': 8,
    # 4-key
    'FortuneDrum': 4, 'Cymbals': 4,
}

def dl_one(item):
    inst, i = item
    out = os.path.join(BASE_DIR, inst)
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, f'{i}.mp3')
    if os.path.exists(p) and os.path.getsize(p) > 1000:
        return (inst, i, os.path.getsize(p))
    for attempt in range(8):
        h = HOSTS[attempt % len(HOSTS)]
        try:
            req = urllib.request.Request(h + f'{inst}/{i}.mp3', headers={'User-Agent': 'Mozilla/5.0'})
            d = urllib.request.urlopen(req, timeout=25).read()
            if len(d) > 1000:
                open(p, 'wb').write(d)
                return (inst, i, len(d))
        except Exception as e:
            pass
        time.sleep(0.4 + 0.3 * (attempt % 3))
    return (inst, i, 0)

if __name__ == '__main__':
    items = [(inst, i) for inst, n in INSTRUMENTS.items() for i in range(n)]
    if len(sys.argv) > 1:
        items = [x for x in items if x[0] in sys.argv[1:]]
    print('total', len(items), flush=True)
    t0 = time.time()
    fails = []
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for inst, i, sz in ex.map(dl_one, items):
            done += 1
            if sz == 0:
                fails.append((inst, i))
            if done % 40 == 0:
                print('progress', done, '/', len(items), 'fails', len(fails), 'sec', round(time.time()-t0, 1), flush=True)
    print('DONE', done, 'fails', fails, 'sec', round(time.time()-t0, 1), flush=True)
