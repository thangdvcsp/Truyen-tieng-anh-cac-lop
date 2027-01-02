from r import *
D='.........................................................................'
WF='Write the correct form of the word in brackets.'
parts=[
P('Part I. Pronunciation',PRON,'row',[
 ['h[ea]lthy','br[ea]kfast','*p[ea]ceful','w[ea]ther'],
 ['[ch]emistry','s[ch]ool','*[ch]eap','te[ch]nology'],
 ['harvest[ed]','celebrat[ed]','*relax[ed]','decorat[ed]']]),
P('',STRESS,'row',[
 ['peaceful','harvest','*relax','village'],
 ['traditional','community','*ceremony','activity']]),
P('Part II. Word form','Choose the correct form of the word or verb to complete each sentence.','mc',__import__('wfmc').W['lop8/de-cuoi-ki-1-de2.html']+0*[
 ('Life in the countryside is ............... than life in a big city. (PEACE)','more peaceful'),
 ('Many teenagers feel ............... when they have too many exams at the same time. (STRESS)','stressed'),
 ('The Cham people are famous for their ............... pottery. (TRADITION)','traditional'),
 ('My grandfather drives much ............... than my father does. (CAREFUL)','more carefully')]),
P('Part III. Vocabulary and Grammar','Choose the best answer A, B, C or D.','mc',[
 ("I don't mind ___ the dishes, but my brother detests ___ them.",['do / doing','*doing / doing','to do / to do','doing / to do']),
 ('Nam paints ___ than anyone else in our art club.',['more beautiful','*more beautifully','most beautifully','beautifuller']),
 ('Mai was under a lot of pressure, ___ she talked to the school counsellor.',['but','or','*so','because']),
 ('___ rice do the Ede people grow each year? – Enough for the whole village.',['How many','*How much','How often','How long']),
 ('My family always has ___ big meal together on ___ first day of Tết.',['a / a','the / Ø','*a / the','Ø / the']),
 ('If the weather ___ fine tomorrow, the villagers ___ the rice.',['is / harvest','will be / will harvest','*is / will harvest','was / would harvest']),
 ('Many teenagers feel peer ___ to buy expensive phones like their friends.',['*pressure','stress','power','force']),
 ('___ of the 54 ethnic groups in Viet Nam has the largest population?',['What','*Which','Who','How many']),
 ('Unless we ___ our traditional crafts, they ___ disappear.',['protect / won\'t',"don't protect / will",'*protect / will','will protect / will']),
 ('Lan: "I\'m going to spend a week without my phone." – Minh: "___"',['Yes, I do.','*Wow! That sounds like a real challenge.',"You're welcome.","No, I won't."])]),
P('Part IV. Find the mistake','Choose the underlined part A, B, C or D that needs correcting.','err',[
 ('My cousin {is keen on} {collect} stamps, {and} she has {over} 500 of them.','B → collecting'),
 ('My brother {plays} the guitar {more good} {than} {anyone} in his band.','B → better'),
 ("If you {will} {join} the club, you {will} {make} many new friends.",'A → bỏ "will" (If you join…)')]),
P('Part V. Read and choose','Read the passage and choose the word or phrase (A, B, C or D) that best fits each numbered blank.','cloze',[
 ['but','or','*so','because'],
 ['get','*to getting','to get','getting'],
 ['more slow','slowlier','*more slowly','slowest'],
 ['*used to','are used to','use to','got used to'],
 ['will spend','*spend','spent','spending']],
 passage='Last summer, my parents sent me to stay with my grandparents in a small village for a month. At first I hated the idea because there was no Wi-Fi, ___ I couldn\'t chat with my friends. But soon I got used ___ up early and helping my grandpa in the fields. People there live ___ than people in the city, and they always have time to talk. In the evenings, my grandma told me how children ___ play games under the banyan tree. When I came home, my friends laughed at me. I told them, "If you ___ a month without your phones, you\'ll understand." Guess what? None of them has dared to try it yet!'),
P('Part VI. Reading','Read the passage and choose the best answer.','mc',[
 ('What is the passage mainly about?',['festivals in the Central Highlands','*the long house and family life of the Ede','how to build a wooden house',"Ede women's jobs"]),
 ('After an Ede wedding, ___.',['the wife moves to her husband\'s house',"*the husband lives with his wife's family",'the couple builds a new house',"the children take their father's name"]),
 ('The word "it" in the first paragraph refers to ___.',['*a long house','the clan','the Central Highlands','the family name']),
 ('Where do the Ede welcome guests?',['in the small rooms','*in the front part of the house','at the back of the house','under the floor']),
 ('Why can visitors guess how many families live in a long house?',['Each family has its own gong.','The oldest woman tells them.','*The house gets longer when a new family joins.','Each family has its own door.'])],
 passage='The Ede people in the Central Highlands live in long houses. A long house can be more than 100 metres long, and several families of the same clan live in it together. In Ede society, women play the most important role. When a couple gets married, the husband moves to his wife\'s house, and the children take their mother\'s family name. The oldest woman usually makes the important decisions.\nA long house has two main parts. The front part is for guests and village meetings, and a big gong often hangs there. The back part is divided into small rooms, one for each family. When a new family joins, the house is simply made longer. So visitors can guess how many families live in a long house just by looking at its length.'),
P('Part VII. Rewrite the sentences','Complete the second sentence so that it has the same meaning as the first one.','open',[
 (f'Nam runs faster than Minh.<div class="ln">→ Minh doesn\'t {D}</div>',"Minh doesn't run as fast as Nam."),
 (f"If you don't wear a helmet, you will get hurt.<div class=\"ln\">→ Unless {D}</div>",'Unless you wear a helmet, you will get hurt.'),
 (f"People don't wash their clothes in the river any more.<div class=\"ln\">→ People used {D}</div>",'People used to wash their clothes in the river.'),
 (f'I find collecting coins interesting.<div class="ln">→ I am interested {D}</div>',"I am interested in collecting coins.")]),
P('Part VIII. Make sentences','Use the words given to write complete sentences.','open',[
 (f"she / not enjoy / play / computer games / , / but / she / love / read<div class=\"ln\">→ {D}</div>","She doesn't enjoy playing computer games, but she loves reading."),
 (f'how much / time / you / spend / online / every day?<div class="ln">→ {D}</div>','How much time do you spend online every day?'),
 (f'If / we / not save / water / now / , / we / not have / enough / future<div class="ln">→ {D}</div>',"If we don't save water now, we won't have enough in the future."),
 (f"my grandparents / not use / smartphones / , / but / they / enjoy / watch / TV<div class=\"ln\">→ {D}</div>","My grandparents don't use smartphones, but they enjoy watching TV.")]),
]
N=build(OUT+'lop8/de-cuoi-ki-1-de2.html','ĐỀ THI THỬ CUỐI KÌ 1 – TIẾNG ANH 8 (ĐỀ 2)','Unit 1–6 · Thời gian: 45 phút · 40 câu (mỗi câu 0,25 điểm)',parts)
print(N)
