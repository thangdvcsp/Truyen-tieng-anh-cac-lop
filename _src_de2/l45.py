from r import *
def L45(path,title,sub,odd,picw,mc,mbox,match,wbox,wpass,wans,story,tf,rmc,order):
    PRI(path,title,sub,[
     P('Part I. Odd one out','Khoanh từ khác loại.','row',odd),
     P('Part II. Look and write','Nhìn tranh, sắp xếp chữ cái thành từ đúng.','picw',picw),
     P('Part III. Choose the right word','Chọn từ đúng để hoàn thành câu.','mc',mc),
     P('Part IV. Read and match','Nối câu hỏi với câu trả lời đúng. Viết chữ cái (có 1 câu trả lời thừa).','match',match,box=mbox),
     P('Part V. Read and complete','Điền từ trong khung vào chỗ trống (có 1 từ thừa).','wbox',wans,passage=wpass,box=wbox),
     P('Part VI. Read the story','Đọc truyện. Câu 23–24 viết T (đúng) hoặc F (sai); câu 25–27 khoanh đáp án đúng.','tf',tf,passage=story),
     P('','','mc',rmc),
     P('Part VII. Put the words in order','Sắp xếp các từ thành câu đúng.','open',order)],headfile='head_pri45.html')
