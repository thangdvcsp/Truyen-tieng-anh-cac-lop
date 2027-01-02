from r import *
def L3(path,title,sub,picw,mc,mbox,match,wbox,wpass,wans,story,tf,rmc,order):
    PRI(path,title,sub,[
     P('Part I. Look and choose','Nhìn tranh, chọn từ viết đúng chính tả.','picw',picw),
     P('Part II. Choose the right word','Chọn từ đúng để hoàn thành câu.','mc',mc),
     P('Part III. Read and match','Nối câu hỏi với câu trả lời đúng. Viết chữ cái (có 1 câu trả lời thừa).','match',match,box=mbox),
     P('Part IV. Read and complete','Điền từ trong khung vào chỗ trống (có 1 từ thừa).','wbox',wans,passage=wpass,box=wbox),
     P('Part V. Read the story','Đọc truyện. Câu 19–20 viết T (đúng) hoặc F (sai); câu 21–22 khoanh đáp án đúng.','tf',tf,passage=story),
     P('','','mc',rmc),
     P('Part VI. Put the words in order','Sắp xếp các từ thành câu đúng.','open',order)])
