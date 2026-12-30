from lib import *
PARTS = [
G([
 ("When I came home last night, my parents ______ TV.", "were watching", ["watched", "are watching", "have watched"]),
 ("This is the most interesting film I ______.", "have ever seen", ["ever see", "had ever seen", "am ever seeing"]),
 ("English ______ in many countries around the world.", "is spoken", ["speaks", "is speaking", "spoke"]),
 ("If I were you, I ______ more vegetables.", "would eat", ["will eat", "eat", "ate"]),
 ("Do you know the girl ______ is standing next to the teacher?", "who", ["which", "whose", "whom she"]),
 ("My father gave up ______ ten years ago.", "smoking", ["smoke", "to smoke", "smoked"]),
 ("Our school has ______ students than yours.", "fewer", ["less", "little", "few"]),
 ("You haven't finished your homework yet, ______?", "have you", ["haven't you", "did you", "do you"]),
 ("She has lived in Ha Noi ______ she was ten.", "since", ["for", "when", "during"]),
 ("It took us two hours ______ to the top of the mountain.", "to climb", ["climbing", "climb", "climbed"]),
]),
WF([
 ("The ______ of the new park made the local people very happy.", "construction", ["construct", "constructive", "constructed"]),
 ("Ha Long Bay is famous for its ______ scenery.", "beautiful", ["beauty", "beautifully", "beautify"]),
 ("Please drive ______. The road is wet.", "carefully", ["careful", "care", "careless"]),
]),
ERR([
 ("My sister {enjoy} {going} out {with} her friends {at} weekends.", 0, "enjoys"),
 ("The students {who} went {on} the trip {to} Hue {was} very excited.", 3, "were"),
 ("In the city {centre}, there {usually} {are} a lot of traffic {during} rush hour.", 2, "is"),
]),
SIGN([
 ("NO MOBILE PHONES<br>IN THE EXAM ROOM", "What does this sign mean?", "You must not use your phone in the exam room.", ["You can call your friends in the exam room.", "Phones are sold in the exam room.", "You must bring your phone to the exam room."]),
 ("MUSEUM<br>Closed on Mondays · Free entry for students", "Which is TRUE?", "Students don't have to pay to enter the museum.", ["The museum opens every day.", "Students can't visit the museum.", "The museum is only open on Mondays."]),
 ("KEEP OFF THE GRASS", "What does this sign tell you to do?", "Don't walk on the grass.", ["Cut the grass.", "Sit on the grass.", "Water the grass."]),
]),
CLOZE("""Living in a big city has both advantages and disadvantages. On the one hand, people in cities can easily [] good schools, hospitals and shopping centres. There are also more job opportunities, so many young people move to the city [] they finish university. On the other hand, city life can be stressful. The streets are often crowded and noisy, and the air is [] polluted. Housing is also very [], so many families have to live in small flats. [] these problems, most people still prefer living in the city.""",
[("access", ["reach to", "arrive", "get"]),
 ("after", ["before", "while", "until"]),
 ("heavily", ["heavy", "heaviness", "heavier"]),
 ("expensive", ["cheap", "wide", "popular"]),
 ("Despite", ["Although", "Because", "However"])]),
READ("""Nguyen Thi Hoa is a 15-year-old girl from a small village in Ha Giang. Every morning she gets up at 4:30 a.m. and walks nearly two hours to get to school. The road is steep and muddy, especially in the rainy season. Many of her classmates have dropped out of school to help their parents on the farm, but Hoa has never given up.
Hoa's favourite subject is English. Because her school doesn't have a computer room, she practises by listening to an old radio her grandfather gave her. In the evenings, she helps the younger children in her village with their homework.
Last year, Hoa won first prize in a provincial English speaking contest. With the prize money, she bought books for the village library. She hopes to become a teacher and return to her village one day.""",
[("How does Hoa get to school?", "She walks.", ["She cycles.", "She goes by bus.", "Her father drives her."]),
 ("Why is the road difficult, especially in the rainy season?", "It is steep and muddy.", ["It is very long and flat.", "There are too many cars.", "It is near a river."]),
 ("The phrase \"dropped out of\" in paragraph 1 is closest in meaning to ______.", "left", ["joined", "visited", "built"]),
 ("How does Hoa practise English?", "By listening to an old radio", ["By using the school computer room", "By going to an English centre", "By talking to foreign tourists"]),
 ("What did Hoa do with the prize money?", "She bought books for the village library.", ["She bought a new radio.", "She gave it to her grandfather.", "She paid for a computer course."]),
 ("Which word best describes Hoa?", "determined", ["lazy", "selfish", "shy"]),
]),
CB([
 ("The boy is my cousin. You met him at the party.", "The boy whom you met at the party is my cousin.", ["The boy whose you met at the party is my cousin.", "The boy which you met him at the party is my cousin.", "You met the boy at the party whom is my cousin."]),
 ("She was ill. She went to school.", "Although she was ill, she went to school.", ["Because she was ill, she went to school.", "She was ill, so she went to school.", "Despite she was ill, she went to school."]),
 ("He didn't study hard. He failed the test.", "If he had studied hard, he wouldn't have failed the test.", ["If he studied hard, he wouldn't fail the test.", "If he had studied hard, he would have failed the test.", "Unless he studied hard, he would fail the test."]),
]),
TR([
 ("They will open a new hospital next month.", "A new hospital will be opened next month.", ["A new hospital will open them next month.", "A new hospital was opened next month.", "A new hospital is opening by them next month."]),
 ("\"Do you like Vietnamese food?\" Tom asked me.", "Tom asked me if I liked Vietnamese food.", ["Tom asked me do I like Vietnamese food.", "Tom asked me if did I like Vietnamese food.", "Tom asked me that I liked Vietnamese food."]),
 ("Nobody in my class is taller than Nam.", "Nam is the tallest student in my class.", ["Nam is shorter than everyone in my class.", "Nam is as tall as nobody in my class.", "Everyone in my class is taller than Nam."]),
]),
RO([
 ["Excuse me. Could you tell me the way to the post office?", "Sure. Go straight ahead and turn left at the traffic lights.", "Is it far from here?", "No, it's only about five minutes on foot.", "Thank you very much."],
 ["Recycling is one of the easiest ways to protect the environment.", "For example, old newspapers can be made into new paper.", "Plastic bottles can also be turned into clothes or bags.", "So before you throw something away, think about whether it can be recycled."],

 ["Hello, Mai. You look tired today.", "Yes, I stayed up late to finish my project.", "You should go to bed earlier. Sleep is very important.", "You're right. I'll try tonight."],
 ["Dear Sir or Madam,", "I am writing to ask for information about your summer English course.", "Could you tell me how long the course is and how much it costs?", "I look forward to hearing from you.", "Yours faithfully, Tran Minh"],
]),
]
