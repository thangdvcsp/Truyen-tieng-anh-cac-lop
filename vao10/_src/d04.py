from lib import *
PARTS = [
G([
 ("I ______ my homework yet, so I can't go out.", "haven't finished", ["didn't finish", "don't finish", "wasn't finishing"]),
 ("By the time we arrived at the station, the train ______.", "had left", ["left", "has left", "leaves"]),
 ("The letter ______ yesterday, so it will arrive soon.", "was sent", ["sent", "is sent", "has been sending"]),
 ("If I had enough money, I ______ a new laptop.", "would buy", ["will buy", "buy", "would have bought"]),
 ("She asked me ______ I could help her with the bags.", "if", ["that", "what", "so"]),
 ("This is the house ______ I lived when I was a child.", "where", ["which", "when", "who"]),
 ("They decided ______ the trip because of the storm.", "to postpone", ["postponing", "postpone", "postponed"]),
 ("The film was so ______ that I fell asleep.", "boring", ["bored", "bore", "boredom"]),
 ("We didn't go out ______ the heavy rain.", "because of", ["because", "although", "despite of"]),
 ("Minh can hardly swim, ______ he?", "can", ["can't", "does", "doesn't"]),
 ("There is ______ water in the bottle. I'm afraid we need to buy some more.", "little", ["a little", "few", "a few"]),
]),
ERR([
 ("She {has} been {working} as a nurse {since} ten years {now}.", 2, "for"),
 ("If you {will study} harder, you {will} {pass} the exam {easily}.", 0, "study"),
 ("The book {which} I borrowed {it} from the library {is} very {interesting}.", 1, "bỏ it"),
 ("My father {usually} {goes} to work {by} his car {every} morning.", 2, "in"),
]),
COMM([
 ("Nga: \"I'm sorry I'm late.\" – Teacher: \"______\"", "That's all right. Come in.", ["You're welcome.", "Yes, you are.", "I'm sorry too."]),
 ("Phong: \"What do you think about online learning?\" – Hai: \"______\"", "I think it's useful, but it can be boring.", ["I'm learning online now.", "Yes, I think so.", "I don't know where it is."]),
]),
CLOZE("""Choosing a career is one of the most important [] a teenager has to make. Some students choose a job because it is well-paid, while [] follow their parents' advice. However, experts say that you should choose a job you are really [] in. Before deciding, you should find out what skills the job requires. You can also talk to people [] already do that job. In addition, vocational training is a good [] for students who prefer practical work. Remember that there is no "perfect" job. The best job is the one that [] your interests and abilities.""",
[("decisions", ["decides", "decisive", "deciding"]),
 ("others", ["another", "other", "the other"]),
 ("interested", ["interesting", "interest", "interestingly"]),
 ("who", ["which", "whose", "whom"]),
 ("choice", ["choose", "chosen", "choosing"]),
 ("suits", ["fits in", "meets with", "agrees to"])]),
READ("""Robots are becoming more and more common in our daily lives. In factories, robots have done heavy and dangerous jobs for many years. Now they are also appearing in hospitals, restaurants and even homes.
In some hospitals in Japan, robots help nurses lift patients out of bed. In restaurants, robot waiters carry food to customers' tables. At home, robot vacuum cleaners clean the floor while their owners are at work.
Robots have many advantages. They never get tired, they can work 24 hours a day and they rarely make mistakes. However, many people are worried that robots will take their jobs. A report says that by 2030, robots may replace about 800 million workers around the world.
Not everyone agrees with this. Some experts believe robots will also create new jobs, such as robot designers and repairers. They say that people should learn new skills, especially in technology, to be ready for the future.""",
[("What is the best title for the passage?", "Robots in Our Lives", ["How to Build a Robot", "Japanese Hospitals", "Jobs in Restaurants"]),
 ("In Japanese hospitals, robots help nurses ______.", "lift patients out of bed", ["cook meals for patients", "clean the floor", "carry food to customers"]),
 ("Which is NOT mentioned as an advantage of robots?", "They are cheap to buy.", ["They never get tired.", "They can work 24 hours a day.", "They rarely make mistakes."]),
 ("The word \"replace\" in paragraph 3 is closest in meaning to ______.", "take the place of", ["help", "pay", "train"]),
 ("According to the last paragraph, robots may create jobs such as ______.", "robot repairers", ["nurses", "waiters", "factory workers"]),
 ("What do some experts advise people to do?", "Learn new skills, especially in technology", ["Stop using robots", "Work 24 hours a day", "Move to Japan"]),
]),
SYN([
 ("CLOSEST: Many old buildings in the town have been <u>pulled down</u>.", "destroyed", ["repaired", "painted", "built"]),
 ("OPPOSITE: The test was <u>easy</u>, so most of us got good marks.", "difficult", ["simple", "short", "useful"]),
 ("OPPOSITE: My grandfather is a very <u>generous</u> man; he often gives money to the poor.", "mean", ["kind", "rich", "friendly"]),
]),
TR([
 ("The last time I went to the zoo was in 2020.", "I haven't been to the zoo since 2020.", ["I have been to the zoo since 2020.", "I went to the zoo for 2020.", "I didn't go to the zoo until 2020."]),
 ("It's not necessary for you to wear a uniform today.", "You don't have to wear a uniform today.", ["You mustn't wear a uniform today.", "You must wear a uniform today.", "You can't wear a uniform today."]),
 ("\"Why are you crying?\" Mum asked my sister.", "Mum asked my sister why she was crying.", ["Mum asked my sister why was she crying.", "Mum asked my sister why are you crying.", "Mum asked my sister if she cried."]),
 ("She is the best singer in our class.", "Nobody in our class sings as well as she does.", ["Everybody in our class sings better than she does.", "She sings worse than everybody in our class.", "Nobody in our class sings worse than she does."]),
]),
RO([
 ["Hello. Can I help you?", "Yes, I'm looking for a T-shirt for my brother.", "What size does he wear?", "Medium, I think. How much is this blue one?", "It's 150,000 dong."],
 ["Water is very important for our health.", "Our bodies are about 60 percent water.", "If we don't drink enough, we may feel tired and get headaches.", "That's why doctors advise us to drink about two litres of water a day."],
 ["Dear Lan,", "I'm having a birthday party next Saturday evening.", "It will be at my house from 6 p.m. to 9 p.m.", "I really hope you can come.", "Best wishes, Hoa"],
 ["Last Sunday, our class went on a trip to Cuc Phuong National Park.", "We left school at 6 a.m. and arrived there at about 9 a.m.", "We walked through the forest and saw a thousand-year-old tree.", "In the afternoon we had a picnic, and then we went home, tired but happy."],
]),
]
