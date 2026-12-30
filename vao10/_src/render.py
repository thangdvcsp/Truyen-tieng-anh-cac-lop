import random, re, html, importlib, sys, os, itertools
L = 'ABCD'
CSS = open(os.path.join(os.path.dirname(__file__), 'style.css')).read()

def esc(s):
    # allow <u>, <b>, <i>, <br> in source
    return s

def build(num, D):
    rng = random.Random(1000 + num)
    # count mc-like questions to balance keys
    nq = sum(len(p['items']) for p in D['parts'] if p['kind']!='err')
    targets = [i % 4 for i in range(nq)]
    rng.shuffle(targets)
    ti = iter(targets)
    out = []; key = []; n = 0
    roman = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
    for pi, p in enumerate(D['parts']):
        a, b = n + 1, n + len(p['items'])
        out.append(f'<h2>Part {roman[pi]}. {p["title"]}</h2><p class="ins">{p["ins"]} (Questions {a}–{b})</p>' if a != b else f'<h2>Part {roman[pi]}. {p["title"]}</h2><p class="ins">{p["ins"]}</p>')
        if p.get('passage'):
            txt = p['passage']
            if p['kind'] == 'cloze':
                k = 0
                def rep(m):
                    nonlocal k
                    k += 1
                    return f'<b>({n + k})</b> ______'
                txt = re.sub(r'\[\]', rep, txt)
            paras = ''.join(f'<p class="p">{x.strip()}</p>' for x in txt.strip().split('\n') if x.strip())
            out.append(f'<div class="pass">{paras}</div>')
        for it in p['items']:
            n += 1
            kind = p['kind']
            if kind == 'err':
                sent, ci = it[0], it[1]
                segs = re.findall(r'\{(.*?)\}', sent)
                assert len(segs) == 4, sent
                c = [0]
                def mk(m):
                    i = c[0]; c[0] += 1
                    return f'<span class="mk"><u>{m.group(1)}</u><b>{L[i]}</b></span>'
                s = re.sub(r'\{(.*?)\}', mk, sent)
                out.append(f'<div class="q"><span class="n">{n}.</span> {s}</div>')
                key.append((n, L[ci], segs[ci] + (' → ' + it[2] if len(it) > 2 else '')))
                continue
            if kind == 'ro':
                sents = it if isinstance(it, list) else it['s']
                k = len(sents)
                labels = 'abcde'[:k]
                perm = list(range(k)); rng.shuffle(perm)
                while perm == list(range(k)): rng.shuffle(perm)
                # perm[j] = index of sentence shown with label j
                shown = [sents[i] for i in perm]
                lab_of = {perm[j]: labels[j] for j in range(k)}
                correct = [lab_of[i] for i in range(k)]
                opts = {tuple(correct)}
                while len(opts) < 4:
                    q = correct[:]
                    if rng.random() < .6:
                        i, j = rng.sample(range(1, k), 2) if k > 2 else (0, 1)
                    else:
                        i, j = rng.sample(range(k), 2)
                    q[i], q[j] = q[j], q[i]
                    opts.add(tuple(q))
                opts = list(opts); opts.remove(tuple(correct)); rng.shuffle(opts)
                t = next(ti); opts.insert(t, tuple(correct))
                body = ''.join(f'<div class="ln">{labels[j]}. {shown[j]}</div>' for j in range(k))
                os_ = ''.join(f'<span>{L[i]}. {" – ".join(o)}</span>' for i, o in enumerate(opts))
                out.append(f'<div class="q"><span class="n">{n}.</span>{body}<div class="opts">{os_}</div></div>')
                key.append((n, L[t], ' – '.join(correct)))
                continue
            if kind == 'sign':
                notice, stem, cor, wr = it
                stemh = f'<div class="ln">{stem}</div>'
            elif kind == 'cloze':
                cor, wr = it; stem = ''; notice = None
            else:
                stem, cor, wr = it
                notice = None
            opts = list(wr); rng.shuffle(opts)
            t = next(ti); opts.insert(t, cor)
            mx = max(len(re.sub('<.*?>', '', o)) for o in opts)
            cls = 'opts' if mx <= 17 else ('opts w2' if mx <= 40 else 'opts w1')
            os_ = ''.join(f'<span>{L[i]}. {o}</span>' for i, o in enumerate(opts))
            if kind == 'cloze':
                out.append(f'<div class="q row"><span class="n">{n}.</span><div class="{cls}">{os_}</div></div>')
            elif kind == 'sign':
                out.append(f'<div class="q"><span class="n">{n}.</span><div class="sgn">{notice}</div><div class="ln">{stem}</div><div class="{cls}">{os_}</div></div>')
            else:
                out.append(f'<div class="q"><span class="n">{n}.</span> {stem}<div class="{cls}">{os_}</div></div>')
            key.append((n, L[t], ''))
    assert n == 40, (num, n)
    title = f'ĐỀ ÔN THI VÀO LỚP 10 – SỐ {num:02d}'
    head = f'<h1>{title}</h1><div class="sub">Môn: Tiếng Anh · Thời gian: 60 phút · 40 câu trắc nghiệm (mỗi câu 0,25 điểm)</div><div class="info">Họ và tên: ................................................................ Lớp: ................ Điểm: ............</div>'
    rows = ''
    for i in range(0, 40, 10):
        rows += '<tr>' + ''.join(f'<td><b>{k[0]}.</b> {k[1]}</td>' for k in key[i:i+10]) + '</tr>'
    expl = ''.join(f'<li><b>{k[0]}.</b> {k[2]}</li>' for k in key if k[2])
    keyh = f'<div id="key"><h2>ĐÁP ÁN – ĐỀ SỐ {num:02d}</h2><table class="k">{rows}</table>' + (f'<p class="ins" style="margin-top:6px">Ghi chú:</p><ul class="ex">{expl}</ul>' if expl else '') + '</div>'
    return title, head + ''.join(out) + keyh, key

def page(title, body, gv=False):
    js = '<script>var b=document.getElementById("kb");b&&(b.onclick=function(){document.getElementById("key").classList.toggle("on");document.body.classList.toggle("ans");b.textContent=document.body.classList.contains("ans")?"Ẩn đáp án":"Hiện đáp án"})</script>'
    btn = '' if gv else '<button id="kb">Hiện đáp án</button><a id="hm" href="index.html">☰ Danh sách đề</a>'
    return f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body class="{"gv" if gv else ""}">{body}{btn}{js}</body></html>'
