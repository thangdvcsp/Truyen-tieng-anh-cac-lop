"""Renderer cho Đề 2. Dùng: from r import *; build(path, title, sub, parts)
Part = dict(h, ins, kind, items, passage, key_label)
kinds:
  row   : items = [('n?', ['*A','B',...])]  -> 4 cột, dấu * = đáp án; hỗ trợ [xx] = gạch chân
  mc    : items = [(stem, ['*opt',...])]    -> ___ = chỗ trống
  open  : items = [(stem, answer)]          -> câu tự luận, stem có ......
  err   : items = [(stem_with_{}, 'A → fix')]
  cloze : passage có (n) ___ ; items = [[opts]]
"""
import re, html, os
OUT='/home/claude/truyen-tieng-anh-cac-lop/'
HEAD = open(os.path.join(os.path.dirname(__file__), 'head.html')).read()
BL = '<span class="bl">________</span>'
L = 'ABCD'

def u(s):
    return re.sub(r'\[(.+?)\]', r'<u>\1</u>', s)

import random
_POS=[]
def _reset(seed):
    global _POS
    global _POS3
    rnd=random.Random(seed); _POS=[]; _POS3=[]
    for _ in range(20):
        b=list(range(4)); rnd.shuffle(b); _POS+=b
        b=list(range(3)); rnd.shuffle(b); _POS3+=b
def _place(opts):
    if not _POS or any(o.startswith('!') for o in opts): return [o.lstrip('!') for o in opts]
    t=_POS.pop(0) if len(opts)==4 else _POS3.pop(0); c=[o for o in opts if o.startswith('*')][0]; rest=[o for o in opts if not o.startswith('*')]
    rest.insert(t,c); return rest
def missp(w):
    rnd=random.Random(w); c=[]
    for i in range(1,len(w)-1):
        if w[i]!=w[i+1] and w[i].isalpha() and w[i+1].isalpha(): c.append(w[:i]+w[i+1]+w[i]+w[i+2:])
    sub={'a':'e','e':'a','i':'e','o':'u','u':'o','y':'i'}
    for i,ch in enumerate(w):
        if i and ch in sub: c.append(w[:i]+sub[ch]+w[i+1:])
    for i,ch in enumerate(w):
        if i and ch.isalpha() and ch not in 'aeiou': c.append(w[:i]+ch+w[i:])
    c=[x for x in dict.fromkeys(c) if x!=w]
    rnd.shuffle(c); return c[:2]
def opts_html(opts):
    if isinstance(opts,str): opts=opts.split('|')
    opts=_place(opts)
    clean = [o.lstrip('*') for o in opts]
    ans = [i for i, o in enumerate(opts) if o.startswith('*')]
    assert len(ans) == 1, opts
    mx = max(len(c) for c in clean)
    if len(clean)==3: cls = 'opts w3' if mx <= 30 else 'opts w1'
    else:
        cls = 'opts' + (' w2' if mx > 24 else '') if mx <= 48 else 'opts w1'
    spans = ''.join(f'<span>{L[i]}. {u(c)}</span>' for i, c in enumerate(clean))
    return f'<div class="{cls}">{spans}</div>', L[ans[0]]

def stem(s):
    s = u(s).replace('___', BL)
    return s

def build(path, title, sub, parts, start=1, headfile=None):
    _reset(path)
    n = start
    body = [f'<h1>{title}</h1><div class="sub">{sub}</div><div class="info">Họ và tên: ................................................................ Lớp: ................ Điểm: ............</div>']
    key = []
    for p in parts:
        body.append((f'<h2>{p["h"]}</h2>' if p['h'] else '')+f'<p class="ins">{p["ins"]}</p>')
        if p.get('box'):
            if p['kind']=='match':
                body.append('<div class="obox">'+''.join(f'<span>{chr(97+i)}. {b}</span>' for i,b in enumerate(p['box']))+'</div>')
            else:
                body.append('<div class="box">'+' · '.join(p['box'])+'</div>')
        if p.get('passage'):
            ps = p['passage']
            if p['kind'] in ('cloze','wbox'):
                k = n
                def rep(m):
                    nonlocal k
                    r = f'<b>({k})</b> {BL}'; k += 1; return r
                ps = re.sub(r'___', rep, ps)
            for para in ps.split('\n'):
                body.append(f'<p class="p">{u(para)}</p>')
        ks = []
        for it in p['items']:
            kind = p['kind']
            if kind == 'row':
                oh, a = opts_html(it)
                body.append(f'<div class="q row"><span class="n">{n}.</span>{oh}</div>'); ks.append(f'{n} {a}')
            elif kind == 'cloze':
                oh, a = opts_html(it)
                body.append(f'<div class="q row"><span class="n">{n}.</span>{oh}</div>'); ks.append(f'{n} {a}')
            elif kind == 'mc':
                s, o = it
                oh, a = opts_html(o)
                body.append(f'<div class="q"><span class="n">{n}.</span>{stem(s)}{oh}</div>'); ks.append(f'{n} {a}')
            elif kind == 'open':
                s, a = it
                body.append(f'<div class="q"><span class="n">{n}.</span>{u(s)}</div>'); ks.append(f'{n} {a}')
            elif kind == 'pic':
                e, o = it
                oh, a = opts_html(o)
                body.append(f'<div class="q row prow"><span class="n">{n}.</span><span class="pic">{e}</span>{oh}</div>'); ks.append(f'{n} {a}')
            elif kind == 'picw':
                e, l, a = it
                oh, a2 = opts_html(['*'+a]+missp(a))
                body.append(f'<div class="q row prow"><span class="n">{n}.</span><span class="pic">{e}</span>{oh}</div>'); ks.append(f'{n} {a2}')
            elif kind in ('tf','match'):
                q, a = it
                body.append(f'<div class="q"><span class="n">{n}.</span>{q} &nbsp;……</div>'); ks.append(f'{n} {a}')
            elif kind == 'wbox':
                ks.append(f'{n} {it}')
            elif kind == 'err':
                s, a = it
                i = 0
                def mk(m):
                    nonlocal i
                    r = f'<span class="mk"><u>{m.group(1)}</u><b>{L[i]}</b></span>'; i += 1; return r
                s2 = re.sub(r'\{(.+?)\}', mk, s)
                assert i == 4, s
                body.append(f'<div class="q"><span class="n">{n}.</span>{s2}</div>'); ks.append(f'{n} {a}')
            n += 1
        if p['h'] or not key: key.append((p['h'], ' · '.join(ks)))
        else: key[-1]=(key[-1][0], key[-1][1]+' · '+' · '.join(ks))
    rows = ''.join(f'<tr><td style="width:30%"><b>{h}</b></td><td>{k}</td></tr>' for h, k in key)
    tail = (f'\n<div id="key"><h2>Đáp án (chỉ giáo viên)</h2><table class="k">{rows}</table></div>\n'
            '<a id="hm" href="../index.html#exams">☰ Mục lục</a><button id="kb" onclick="var k=document.getElementById(\'key\');k.classList.toggle(\'on\');this.textContent=k.classList.contains(\'on\')?\'Ẩn đáp án\':\'Hiện đáp án\'">Hiện đáp án</button>\n</body></html>')
    head = (open(os.path.join(os.path.dirname(__file__), headfile)).read() if headfile else HEAD).replace('{{TITLE}}', title)
    doc = head + '\n<body>\n' + ''.join(body) + tail
    open(path, 'w').write(doc)
    open(path.replace('.html', '-gv.html'), 'w').write(head + '\n<body class="gv">\n' + ''.join(body) + tail)
    return n - 1

def P(h, ins, kind, items, passage=None, box=None):
    return dict(h=h, ins=ins, kind=kind, items=items, passage=passage, box=box)

PRON = 'Choose the word whose underlined part is pronounced differently from the others.'
STRESS = 'Choose the word that has a different stress pattern from the others.'

D='.........................................................................'
WF='Write the correct form of the word in brackets.'
MCI='Choose the best answer A, B, C or D.'
ERRI='Choose the underlined part A, B, C or D that needs correcting.'
CLI='Read the passage and choose the word or phrase (A, B, C or D) that best fits each numbered blank.'
RDI='Read the passage and choose the best answer.'
RWI='Complete the second sentence so that it has the same meaning as the first one.'
MSI='Use the words given to write complete sentences.'
def R(*xs): return list(xs)
def RW(s,pre,a): return (f'{s}<div class="ln">→ {pre} {D}</div>',a)
def MS(c,a): return (f'{c}<div class="ln">→ {D}</div>',a)
def STD(path,title,sub,pr,st,wf,mc,er,cl_p,cl,rd_p,rd,rw,ms,wfh=('Part II. Word form',None)):
    parts=[P('Part I. Pronunciation',PRON,'row',pr),P('',STRESS,'row',st),
     P(wfh[0].replace('Part II. Word and verb forms','Part II. Word forms').replace('Part II. Verb forms','Part II. Verb forms'),'Choose the correct form of the word or verb to complete each sentence.','mc',__import__('wfmc').W[path]),
     P('Part III. Vocabulary and Grammar',MCI,'mc',mc),
     P('Part IV. Find the mistake',ERRI,'err',er),
     P('Part V. Read and choose',CLI,'cloze',cl,passage=cl_p),
     P('Part VI. Reading',RDI,'mc',rd,passage=rd_p),
     P('Part VII. Rewrite the sentences',RWI,'open',rw),
     P('Part VIII. Make sentences',MSI,'open',ms)]
    n=build(OUT+path,title,sub,parts); assert n==40,(path,n); print(path,'ok')
VF=('Part II. Verb forms','Write the correct form of the verbs in brackets.')

ORD=lambda c,a:(f'{c}<div class="ln">→ {D}</div>',a)
def PRI(path,title,sub,parts,headfile='head_pri.html'):
    n=build(OUT+path,title,sub,parts,headfile=headfile); print(path,n)

KI={'giua-ki-1':('GIỮA KÌ 1','Unit 1–3'),'cuoi-ki-1':('CUỐI KÌ 1','Unit 1–6'),'giua-ki-2':('GIỮA KÌ 2','Unit 7–9'),'cuoi-ki-2':('CUỐI KÌ 2','Unit 7–12')}
def EX(g,ki,d,pr,st,wf,mc,er,cl_p,cl,rd_p,rd,rw,ms,wfh='Part II. Word forms'):
    """Đề 3/4 lớp 6–9. wf = trắc nghiệm (stem, opts)."""
    path=f'lop{g}/de-{ki}-de{d}.html'
    title=f'ĐỀ THI THỬ {KI[ki][0]} – TIẾNG ANH {g} (ĐỀ {d})'
    sub=f'{KI[ki][1]} · Thời gian: 45 phút · 40 câu (mỗi câu 0,25 điểm)'
    parts=[P('Part I. Pronunciation',PRON,'row',pr),P('',STRESS,'row',st),
     P(wfh,'Choose the correct form of the word or verb to complete each sentence.','mc',wf),
     P('Part III. Vocabulary and Grammar',MCI,'mc',mc),
     P('Part IV. Find the mistake',ERRI,'err',er),
     P('Part V. Read and choose',CLI,'cloze',cl,passage=cl_p),
     P('Part VI. Reading',RDI,'mc',rd,passage=rd_p),
     P('Part VII. Rewrite the sentences',RWI,'open',rw),
     P('Part VIII. Make sentences',MSI,'open',ms)]
    n=build(OUT+path,title,sub,parts); assert n==40,(path,n); print(path,'ok')
