from lib import *
PARTS = [
G([
 ("My mother ______ coffee. She prefers tea.", "doesn't drink", ["don't drink", "isn't drinking", "didn't drink"]),
 ("Mozart ______ more than 600 pieces of music.", "wrote", ["has written", "writes", "was writing"]),
 ("I can't go out now. I ______ my homework yet.", "haven't done", ["didn't do", "don't do", "hadn't done"]),
 ("Mobile phones ______ in class at our school.", "are not allowed", ["don't allow", "are not allowing", "not allowed"]),
 ("If you mix blue and yellow, you ______ green.", "get", ["got", "would get", "had got"]),
 ("Hoa said that she ______ her keys.", "had lost", ["has lost", "loses", "will lose"]),
 ("The man ______ we met at the station was my uncle.", "whom", ["whose", "which", "where"]),
 ("It's no use ______ about the past.", "worrying", ["to worry", "worry", "worried"]),
 ("We arrived late ______ the traffic jam.", "because of", ["because", "although", "in spite of"]),
 ("This is ______ interesting book I have ever read.", "the most", ["a most", "more", "most"]),
 ("He has ______ friends, so he often feels lonely.", "few", ["a few", "little", "a little"]),
 ("Could you please ______ the word in the dictionary?", "look up", ["look after", "look for", "look out"]),
 ("Your parents are coming to the meeting, ______?", "aren't they", ["are they", "don't they", "won't they"]),
]),
WF([
 ("Thanks to the ______ of the Internet, we can talk to people all over the world.", "development", ["develop", "developed", "developing"]),
 ("Lan answered all the questions ______.", "correctly", ["correct", "correction", "corrective"]),
 ("Traffic in big cities is becoming more and more ______.", "dangerous", ["danger", "dangerously", "endanger"]),
]),
COMM([
 ("Nam: \"Shall I carry your bag for you?\" – Mrs Lan: \"______\"", "That's very kind of you.", ["Yes, you shall.", "No, I don't.", "It doesn't matter."]),
 ("Ly: \"What do you do in your free time?\" – Tuan: \"______\"", "I usually play badminton.", ["I'm free on Sunday.", "I'm a student.", "I'm doing my homework now."]),
]),
CLOZE("""English is spoken as a first language by about 380 million people. However, many more people use it as a second or foreign language. In fact, English is the most [] studied language in the world. It is the language of international business, science and the Internet. About 60 percent of all websites are written [] English. If you can speak English well, you will have more chances to get a good job or to study []. You can also make friends with people from different countries. [] English is not easy to learn, it is worth the effort. The best way to learn it is to practise [] day.""",
[("widely", ["wide", "width", "widen"]),
 ("in", ["by", "on", "with"]),
 ("abroad", ["aboard", "foreign", "outside of"]),
 ("Although", ["Because", "So", "Despite"]),
 ("every", ["everyday", "each of", "most"])]),
READ("""Last summer, sixteen-year-old Duc spent two weeks at a summer camp in the mountains of Lao Cai. "It was the best experience of my life," he says.
At the camp, there were no phones or computers. Every morning, the campers got up at 5:30 and did exercise. Then they learnt survival skills, such as how to make a fire, how to read a map and how to give first aid. In the afternoons, they went hiking, rock climbing or kayaking on the river.
At first, Duc found it very hard to live without his phone. "I kept checking my pocket," he laughs. But after a few days, he started to enjoy talking to other campers and looking at the beautiful scenery. He made many new friends from different parts of the country.
The most memorable moment was when his team got lost in the forest. Using the map and compass, they finally found their way back to the camp after three hours. "We were tired and hungry, but very proud of ourselves," Duc says. He has already signed up for the camp again next year.""",
[("How long did Duc stay at the summer camp?", "Two weeks", ["Two days", "Three hours", "A month"]),
 ("What did campers NOT do at the camp?", "Use computers", ["Learn first aid", "Go kayaking", "Do morning exercise"]),
 ("Why did Duc keep checking his pocket?", "He was used to having his phone.", ["He lost his money.", "He had a map in it.", "He was cold."]),
 ("The word \"scenery\" in paragraph 3 is closest in meaning to ______.", "view", ["weather", "food", "people"]),
 ("What happened when his team got lost?", "They found their way back with a map and compass.", ["They called for help with a phone.", "They stayed in the forest all night.", "A teacher came to find them."]),
 ("How did Duc's team feel when they got back?", "Proud", ["Bored", "Angry", "Frightened"]),
 ("The word \"they\" in the last paragraph refers to ______.", "Duc's team", ["the campers' parents", "the teachers", "the trees in the forest"]),
 ("What can we infer about Duc?", "He enjoyed the camp a lot.", ["He will never go camping again.", "He didn't make any friends.", "He prefers staying at home."]),
]),
TR([
 ("Although it rained heavily, the match went on.", "Despite the heavy rain, the match went on.", ["Because of the heavy rain, the match went on.", "It rained heavily, so the match went on.", "Despite it rained heavily, the match went on."]),
 ("I haven't eaten pho for months.", "It's months since I last ate pho.", ["I ate pho a month ago.", "I have eaten pho for months.", "I usually eat pho every month."]),
 ("They say that Mr Ba is a good doctor.", "Mr Ba is said to be a good doctor.", ["Mr Ba says that he is a good doctor.", "Mr Ba is said being a good doctor.", "It is said Mr Ba to be a good doctor."]),
 ("\"Don't be late again,\" the teacher said to Nam.", "The teacher told Nam not to be late again.", ["The teacher told Nam to be late again.", "The teacher asked Nam why he was late.", "The teacher said Nam not be late again."]),
 ("She was so tired that she couldn't walk any further.", "She was too tired to walk any further.", ["She was tired enough to walk further.", "She was not tired, so she walked further.", "She was too tired that she couldn't walk further."]),
]),
RO([
 ["Hello, Ms Ha. Can I ask you a question about the homework?", "Of course, Nam. What is it?", "I don't understand exercise 3.", "Let me explain it to you after class.", "Thank you very much."],
 ["There are many ways to improve your English vocabulary.", "First, you can read short stories or news in English.", "Second, you should write new words in a notebook and review them often.", "Finally, try to use the new words when you speak or write."],
 ["Dear Tom,", "Thanks for your email. I'd love to tell you about my school.", "It's a big school with about 1,200 students.", "My favourite place is the library because it's quiet and has lots of books.", "Write soon, Nam"],
 ["Many old people live alone in our neighbourhood.", "Last month, our class decided to visit them every Sunday.", "We help them clean their houses and listen to their stories.", "They are always very happy to see us."],
]),
]
