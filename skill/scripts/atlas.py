#!/usr/bin/env python3
"""Atlas prompt engine: search / get / compose with scope + material + pose-state + locks.
Usage:
  atlas.py cats
  atlas.py search "<text>" [--cat N] [--fam id] [--limit 10]
  atlas.py get 01.04
  atlas.py compose 01.04 [--level L1|L2|L3] [--eyes E1|E2] [--locks hijab,glasses]
        [--material felt|clay|3d|foam|clayfelt|foamfelt|3dfoam|sugarpastille]
        [--material-text "free-form material description"]
        [--scope character|scene|objects] [--objects "the car and the chairs"]
        [--pose keep|library|edit] [--format txt|json]
Multi-subject: pass --subjects JSON file (see references/multi-subject.md).
"""
import argparse, json, re, sys, glob, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(R, 'data', *p)
load = lambda f: json.load(open(f, encoding='utf-8'))
CATS = load(D('categories.json'))
CAT = {c['id']: c for c in CATS['categories']}
MAT = load(D('materials.json'))
LOCKS = {l['id']: l for l in load(D('locks.json'))}
E1, E2 = open(D('E1.txt')).read(), open(D('E2.txt')).read()
NEG = open(D('negative.txt')).read()
ADV = {'L1': 'gently exaggerate', 'L2': 'boldly exaggerate', 'L3': 'ruthlessly exaggerate'}

def prompts():
    out = []
    for f in sorted(glob.glob(D('prompts', '*.json'))):
        out += load(f)
    return out

def find(pid):
    for p in prompts():
        if p['id'] == pid:
            return p
    sys.exit(f'prompt {pid} not found')

LOOK = r'(?=\s(?:Any existing hair|Silhouette:|Every person|Caricature:|Construction:|Moment:|Attitude:|Outfit:|The eyes stay|Sculpted caricature|Premium cinematic|Full body head))'

def apply_mat(b, t):
    if re.search('Material: ', b) and re.search('Material: [\\s\\S]*?' + LOOK, b):
        return re.sub('Material: [\\s\\S]*?' + LOOK, lambda m: 'Material: ' + t, b, count=1)
    g = re.search(r'((?:anime|2D) eyes\.)\s+([\s\S]*?)\s+(Premium cinematic)', b)
    if g and g.group(2) and not re.match(r'(The eyes|Sculpted)', g.group(2)):
        return b.replace(g.group(0), g.group(1) + ' ' + t + ' ' + g.group(3), 1)
    return re.sub(r'((?:anime|2D) eyes\.)', lambda m: m.group(1) + ' Character material (overrides any other material mentioned): ' + t, b, count=1)

def with_locks(b, ids):
    x = ' '.join(LOCKS[i]['text'] for i in ids if i in LOCKS)
    if not x:
        return b
    m = re.search(r'[^.]*(?:recognizable identity|identity, pose|likeness)[^.]*\.', b)
    return b.replace(m.group(0), m.group(0) + ' ' + x, 1) if m else x + ' ' + b

def core(t):
    m = re.match(r'^Skin, hair, body and clothing (?:in|as) (.*?)\.?$', t, re.S)
    return m.group(1) if m else t.rstrip('.')

def scene_set(theme, mat):
    mat = core(mat)
    theme = re.sub(r'\b(clay|felt|foam|plasticine|wool)\s+', '', theme)
    return (f"Instead of a flat backdrop, place the character inside a full-scale handmade set themed around {theme}, "
            f"built at the character's own scale like a frame from a feature film: every surface, prop, furniture and ground rendered in {mat}. "
            "Props are proportionate to a full-size adult; the character stands on the floor of the space; consistent perspective and lighting; not a miniature toy pile around a figure.")

def compose(p, a):
    b = p['body']
    if a.level and a.level != p['L']:
        b = re.sub(r'(gently|boldly|ruthlessly) exaggerate', ADV[a.level], b).replace(' to the edge of absurdity', '')
        if a.level == 'L3':
            b = b.replace('of this specific face', 'of this specific face to the edge of absurdity')
    if a.eyes and a.eyes != p['E']:
        b = re.sub(r'The eyes stay photoreal and alive:[^.]*\.', lambda m: E2, b) if a.eyes == 'E2' else re.sub(r'Sculpted caricature eyes:[^.]*\.', lambda m: E1, b)
    mat = a.material_text or (MAT.get(a.material) if a.material else None)
    scope = a.scope or 'character'
    if mat and p['fmt'] != 'scene':
        if scope == 'character':
            b = apply_mat(b, mat)
        elif scope == 'scene':
            b = apply_mat(b, mat)
            if p.get('bgc') and p['bgc'] in b:
                b = b.replace(p['bgc'], scene_set(p.get('scene', 'the character\'s world'), mat))
            else:
                b += ' The same material language applies to the whole environment, every prop and the background, not only the character.'
        elif scope == 'objects':
            objs = a.objects or 'the named objects'
            b += (f" Only {objs} in the scene are rendered in {core(mat)}. "
                  "The character and everything else keep the exact look from the reference photo, unchanged; the eyes stay photoreal.")
    b = with_locks(b, [s for s in (a.locks or '').split(',') if s])
    b = re.sub(r'\s+', ' ', b).strip()
    if a.pose == 'keep':
        b = ("Keep the exact pose, body position, camera angle, framing and expression of the reference photo; do not re-pose the subject. " + b)
    elif a.pose == 'edit':
        target = a.objects if (scope == 'objects' and a.objects) else ('the whole scene' if scope == 'scene' else 'the character')
        change = f"Change only {target}: render it in {core(mat)}. " if mat else "Change only what is stated here. "
        b = ("Edit the provided image in place. Keep the same pose, position, camera, framing, lighting, composition and everything not named below exactly as it is. "
             + change + "Preserve the exact recognizable identity and face of every person; the eyes stay photoreal and alive.")
    return b

def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('cats')
    s = sp.add_parser('search'); s.add_argument('q'); s.add_argument('--cat', type=int); s.add_argument('--fam'); s.add_argument('--limit', type=int, default=10)
    g = sp.add_parser('get'); g.add_argument('id')
    c = sp.add_parser('compose'); c.add_argument('id')
    for k in ['level', 'eyes', 'locks', 'material', 'material_text', 'scope', 'objects', 'pose']:
        c.add_argument('--' + k.replace('_', '-'), dest=k)
    c.add_argument('--format', default='txt')
    a = ap.parse_args()
    if a.cmd == 'cats':
        for f in CATS['families']:
            print(f"[{f['id']}] {f['fa']} / {f['en']}: " + ', '.join(f"{i}:{CAT[i]['en']}" for i in f['cats']))
    elif a.cmd == 'search':
        q = a.q.lower(); n = 0
        for p in prompts():
            if a.cat and p['cat'] != a.cat: continue
            if a.fam and p['fam'] != a.fam: continue
            h = ' '.join(str(p.get(k, '')) for k in ['id', 'en', 'fa', 'att', 'sil', 'gag', 'body']).lower()
            if all(w in h for w in q.split()):
                print(p['id'], '|', p['en'], '|', p['fa'], '| viral', p.get('viral')); n += 1
                if n >= a.limit: break
    elif a.cmd == 'get':
        print(json.dumps(find(a.id), ensure_ascii=False, indent=1))
    else:
        p = find(a.id); txt = compose(p, a)
        neg = NEG + (', ' + ', '.join(LOCKS[i]['neg'] for i in (a.locks or '').split(',') if i in LOCKS) if a.locks else '')
        if a.format == 'json':
            print(json.dumps({'id': p['id'], 'prompt': txt, 'negative': neg, 'end_frame': p['end'], 'motion': p['motion']}, ensure_ascii=False, indent=1))
        else:
            print(txt + '\n\nNEGATIVE\n' + neg)

if __name__ == '__main__':
    main()
