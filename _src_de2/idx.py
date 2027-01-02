import re,os
R='/home/claude/truyen-tieng-anh-cac-lop/'
B='https://thangdvcsp.github.io/Truyen-tieng-anh-cac-lop/'
s=open(R+'index.html').read()
s=re.sub(r'<div class="d[34]">.*?</div>|<div class="on">.*?</div>','',s)
for g in range(2,10):
    for ki in ['giua-ki-1','cuoi-ki-1','giua-ki-2','cuoi-ki-2']:
        key=f'lop{g}/de-{ki}-de2-gv.pdf">GV</a></div>'
        if s.count(key)!=1: print('miss',g,ki,s.count(key)); continue
        add=''
        for d in (3,4):
            f=f'lop{g}/de-{ki}-de{d}'
            if os.path.exists(R+f+'.html'):
                add+=f'<div class="d{d}">Đề {d}: <a href="{B}{f}.html">Xem</a> · <a href="{B}{f}.pdf">PDF</a> · <a href="{B}{f}-gv.pdf">GV</a></div>'
        f=f'lop{g}/on-tap-{ki}'
        if os.path.exists(R+f+'.html'):
            add+=f'<div class="on">📘 Ôn ngữ pháp: <a href="{B}{f}.html">Xem</a> · <a href="{B}{f}.pdf">PDF</a></div>'
        s=s.replace(key,key+add)
s=s.replace('<b>Đề 2</b> dùng dạng bài khác Đề 1 (khác loại, sửa lỗi dùng từ, đọc điền từ, viết lại câu…).','<b>Đề 2–4</b>: câu hỏi khác Đề 1, mức độ bằng hoặc khó hơn. <b>📘 Ôn ngữ pháp</b>: 1–2 trang tóm tắt ngữ pháp của đợt thi.')
if '.on{' not in s:
    s=s.replace('</style>','.extb .on{margin-top:2px;font-size:12.5px}</style>',1)
open(R+'index.html','w').write(s)
print('done')
