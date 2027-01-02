import os,re,html
OUT='/home/claude/truyen-tieng-anh-cac-lop/'
KN={'giua-ki-1':'GIỮA KÌ 1','cuoi-ki-1':'CUỐI KÌ 1','giua-ki-2':'GIỮA KÌ 2','cuoi-ki-2':'CUỐI KÌ 2'}
CSS='''@page{size:A4;margin:11mm 13mm}*{box-sizing:border-box}
body{font-family:"Times New Roman",Times,serif;font-size:11pt;line-height:1.3;color:#000;max-width:800px;margin:0 auto;padding:10px}
h1{font-size:15pt;text-align:center;margin:0}.sub{text-align:center;font-size:10.5pt;margin:2px 0 8px;color:#333}
.sec{break-inside:avoid;margin:0 0 8px;border:1px solid #bbb;border-radius:6px;padding:5px 9px}
.sec h2{font-size:12pt;margin:0 0 4px;color:#1f3a7a}.sec h2 small{font-weight:normal;color:#555;font-size:10pt}
table{border-collapse:collapse;width:100%;font-size:10.5pt;margin:2px 0}td,th{border:1px solid #ccc;padding:2px 6px;vertical-align:top;text-align:left}
th{background:#eef2fb}td.f{width:42%;font-weight:bold}ul{margin:3px 0 0 16px;padding:0}li{margin:1px 0}
.ck{margin-top:3px;font-size:10.5pt}.ck b{color:#1f3a7a}
.ans{margin-top:8px;font-size:9.5pt;color:#444;border-top:1px dashed #999;padding-top:4px}
#hm{position:fixed;left:12px;bottom:12px;padding:10px 14px;border-radius:10px;background:#2a2f5c;color:#fff;font:15px system-ui;text-decoration:none}
@media print{#hm{display:none}body{max-width:none;padding:0}}
.cols{columns:2;column-gap:12px}'''
def SHEET(g,ki,units,secs,cols=False):
    path=f'lop{g}/on-tap-{ki}.html'
    title=f'ÔN TẬP NGỮ PHÁP {KN[ki]} – TIẾNG ANH {g}'
    b=[f'<h1>{title}</h1><div class="sub">{units} · Tóm tắt cấu trúc, ví dụ và lỗi hay gặp</div><div class="{"cols" if cols else ""}">']
    ans=[];k=1
    for i,(h,u,rows,notes,checks) in enumerate(secs,1):
        b.append(f'<div class="sec"><h2>{i}. {h} <small>{u}</small></h2>')
        if rows:
            b.append('<table>'+''.join(f'<tr><td class="f">{f}</td><td>{e}</td></tr>' for f,e in rows)+'</table>')
        if notes: b.append('<ul>'+''.join(f'<li>{n}</li>' for n in notes)+'</ul>')
        if checks:
            qs=[]
            for q,a in checks:
                qs.append(f'({k}) {q}'); ans.append(f'({k}) {a}'); k+=1
            b.append('<div class="ck"><b>Tự kiểm tra:</b> '+' &nbsp; '.join(qs)+'</div>')
        b.append('</div>')
    b.append('</div>')
    if ans: b.append('<div class="ans"><b>Đáp án tự kiểm tra:</b> '+' · '.join(ans)+'</div>')
    doc=f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body>'+''.join(b)+'<a id="hm" href="../index.html#exams">☰ Mục lục</a></body></html>'
    open(OUT+path,'w').write(doc); print(path)
