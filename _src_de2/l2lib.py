from r import *
def L2(path,title,sub,pic,picw,mc,box,match,story,tf,rmc,order):
    PRI(path,title,sub,[
     P('Part I. Look and choose','Nhìn tranh, khoanh chữ cái trước từ đúng.','pic',pic),
     P('Part II. Look and choose','Nhìn tranh, chọn từ viết đúng chính tả.','picw',picw),
     P('Part III. Choose the right word','Chọn từ đúng để hoàn thành câu.','mc',mc),
     P('Part IV. Read and match','Nối câu với câu trả lời đúng. Viết chữ cái (có 1 câu trả lời thừa).','match',match,box=box),
     P('Part V. Read the story','Đọc truyện. Câu 15–16 viết T (đúng) hoặc F (sai); câu 17–18 khoanh đáp án đúng.','tf',tf,passage=story),
     P('','','mc',rmc),
     P('Part VI. Put the words in order','Sắp xếp các từ thành câu đúng.','open',order)])
