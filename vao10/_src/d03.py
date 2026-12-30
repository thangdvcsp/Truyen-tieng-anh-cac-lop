from lib import *
PARTS = [
G([
 ("Hurry up! The train ______ in ten minutes.", "leaves", ["left", "has left", "was leaving"]),
 ("While I ______ my bike, it started to rain.", "was riding", ["rode", "am riding", "have ridden"]),
 ("Thousands of trees ______ every year to make paper.", "are cut down", ["cut down", "are cutting down", "have cut down"]),
 ("The teacher told us ______ in the library.", "not to talk", ["not talk", "don't talk", "not talking"]),
 ("Ha Noi, ______ is the capital of Viet Nam, has a history of over 1,000 years.", "which", ["that", "where", "who"]),
 ("Unless you hurry, you ______ the bus.", "will miss", ["miss", "would miss", "missed"]),
 ("I'm tired ______ eating instant noodles every day.", "of", ["with", "at", "in"]),
 ("Lan is good at English, ______ she often helps her classmates.", "so", ["but", "or", "because"]),
 ("Would you mind ______ the window, please?", "opening", ["to open", "open", "opened"]),
 ("My brother couldn't decide ______ to study abroad or not.", "whether", ["if not", "which", "what"]),
 ("We don't have ______ milk left. Can you buy some?", "much", ["many", "a few", "few"]),
 ("The more you practise, ______ you will speak.", "the better", ["the good", "better", "the best"]),
]),
COMM([
 ("Ann: \"Thank you for helping me with my homework.\" – Ben: \"______\"", "It's my pleasure.", ["Yes, I'd love to.", "That's right.", "Not at all bad."]),
 ("Waiter: \"Are you ready to order?\" – Customer: \"______\"", "Yes. I'd like the fish soup, please.", ["Yes, I'm ready to cook.", "No, I don't like ordering.", "Here's your change."]),
 ("Huy: \"Shall we go to the cinema tonight?\" – Lan: \"______\"", "That's a good idea.", ["Yes, we shall.", "I'm sorry to hear that.", "You're welcome."]),
]),
TEXTC("""Dear Grandma,
I hope you are well. [] It was my first time in Phu Quoc, and I loved it.
On the first day, we went snorkelling and saw many colourful fish. [] We ate grilled squid and drank fresh coconut juice.
On the third day, we visited a pepper farm. [] I even bought a small bag of pepper for you!
[] I'll show you the photos when I visit you next weekend.
Love,
Minh""",
[("We have just come back from a four-day holiday on Phu Quoc Island.", ["I am going to Phu Quoc Island next summer.", "I have never been to an island before.", "We stayed at home during the holidays."]),
 ("In the evening, we went to the night market.", ["In the evening, we stayed in our room all the time.", "Snorkelling is a dangerous sport.", "My father can't swim at all."]),
 ("The farmer showed us how pepper is grown and dried.", ["The farmer didn't let us go into the farm.", "We didn't like pepper at all.", "Pepper is grown in cold places."]),
 ("It was a wonderful trip and I'd love to go back one day.", ["It was a boring trip and I'll never go back.", "I hope you will come to Phu Quoc with us now.", "I'm writing to complain about the hotel."]),
]),
READ("""Many students in Viet Nam take extra classes after school. Some go to English centres, while others study Maths or Literature with private tutors. Parents believe that extra classes help their children get better marks and pass important exams, such as the entrance exam to Grade 10.
However, some experts are worried. They say that students who spend too much time studying have little time to rest, play sports or spend time with their families. This can lead to stress and health problems. A recent survey showed that more than 60 percent of Grade 9 students sleep less than seven hours a night.
Experts suggest that students should plan their time carefully. They should take only the extra classes they really need and leave time for exercise and hobbies.""",
[("What is the passage mainly about?", "Extra classes and their effects on students", ["How to become a private tutor", "The best English centres in Viet Nam", "Sports for Grade 9 students"]),
 ("Why do parents want their children to take extra classes?", "To help them get better marks", ["To make them stressed", "To give them more free time", "To help them make friends"]),
 ("The word \"They\" in paragraph 2 refers to ______.", "experts", ["parents", "students", "families"]),
 ("According to the survey, more than 60 percent of Grade 9 students ______.", "sleep less than seven hours a night", ["take extra English classes", "play sports every day", "have private tutors"]),
 ("What do experts advise students to do?", "Plan their time carefully", ["Take as many classes as possible", "Stop doing their hobbies", "Study late every night"]),
], title='Reading comprehension A'),
READ("""The Hmong people live mainly in the mountains of northern Viet Nam, in provinces such as Ha Giang, Lao Cai and Dien Bien. They are famous for their colourful clothes. Hmong women make the clothes by hand, from growing the plants for the cloth to dyeing it with indigo. It can take several months to make one skirt.
The Hmong grow rice and corn on terraced fields on the hillsides. Their houses are usually made of wood, with roofs made of wooden tiles or grass. The most important festival of the Hmong is their New Year, which usually takes place in the twelfth lunar month. During the festival, young people play games, sing folk songs and throw a ball called "pa pao" to each other.""",
[("Where do the Hmong people mainly live?", "In the mountains of northern Viet Nam", ["In big cities", "In the Mekong Delta", "On islands in the south"]),
 ("What colour is used to dye the Hmong clothes?", "indigo", ["red", "yellow", "white"]),
 ("Which of the following is NOT mentioned about Hmong houses?", "They are made of bricks.", ["They are made of wood.", "Some roofs are made of grass.", "Some roofs are made of wooden tiles."]),
 ("When does the Hmong New Year usually take place?", "In the twelfth lunar month", ["In the first lunar month", "In summer", "On 1st January"]),
 ("What is \"pa pao\"?", "A ball", ["A folk song", "A kind of skirt", "A kind of rice"]),
], title='Reading comprehension B'),
TR([
 ("I started learning English five years ago.", "I have learnt English for five years.", ["I learnt English for five years.", "I haven't learnt English for five years.", "I will learn English in five years."]),
 ("Somebody has stolen my bike.", "My bike has been stolen.", ["My bike has stolen.", "My bike was stealing.", "Somebody's bike has been stolen by me."]),
 ("\"I will call you tomorrow,\" Hoa said to me.", "Hoa said she would call me the next day.", ["Hoa said she will call you tomorrow.", "Hoa told me she called me the next day.", "Hoa said I would call her the next day."]),
 ("Although he is rich, he is not happy.", "In spite of being rich, he is not happy.", ["Because he is rich, he is not happy.", "He is rich, so he is not happy.", "In spite of rich, he is not happy."]),
]),
CB([
 ("It was very late. We decided to go home.", "It was so late that we decided to go home.", ["It was such late that we decided to go home.", "It was too late for us to go home.", "Though it was late, we decided to go home."]),
 ("I don't have a bicycle. I can't cycle to school.", "If I had a bicycle, I could cycle to school.", ["If I have a bicycle, I can't cycle to school.", "If I had had a bicycle, I can cycle to school.", "Unless I had a bicycle, I could cycle to school."]),
 ("This is the village. My father was born here.", "This is the village where my father was born.", ["This is the village which my father was born.", "This is the village where my father was born there.", "This is the village who my father was born in."]),
]),
RO([
 ["Hi, Tuan. What are you going to do this summer?", "I'm going to visit my aunt in Hue.", "That sounds great! How long will you stay there?", "About two weeks. What about you?", "I'm going to take a swimming course."],
 ["Bát Tràng is a famous pottery village near Ha Noi.", "It has a history of more than 500 years.", "Visitors can watch the craftsmen make vases and bowls.", "They can even make their own pottery and take it home as a souvenir."],
 ["First, wash the vegetables carefully.", "Then cut them into small pieces.", "After that, heat some oil in a pan and fry the vegetables for three minutes.", "Finally, add some salt and serve the dish hot."],
 ["Teenagers today face a lot of pressure from school.", "One reason is that they have too much homework.", "Another reason is that their parents expect them to get high marks.", "To reduce stress, they should talk to someone they trust and get enough sleep."],
]),
]
