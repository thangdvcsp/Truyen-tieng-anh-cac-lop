from lib import *
PARTS = [
G([
 ("Listen! Someone ______ at the door.", "is knocking", ["knocks", "knocked", "has knocked"]),
 ("We ______ in this town for ten years before we moved to Ha Noi.", "had lived", ["have lived", "live", "are living"]),
 ("A lot of rubbish ______ into the river every day.", "is thrown", ["throws", "is throwing", "threw"]),
 ("If my grandmother ______ younger, she would travel around the world.", "were", ["is", "will be", "has been"]),
 ("Thanh asked me how many brothers I ______.", "had", ["have", "do have", "did have"]),
 ("Do you remember the day ______ we first met?", "when", ["which", "where", "who"]),
 ("Remember ______ the door before you go to bed.", "to lock", ["locking", "lock", "locked"]),
 ("The water was ______ cold for us to swim.", "too", ["so", "such", "enough"]),
 ("Let's go for a walk, ______?", "shall we", ["will we", "don't we", "do we"]),
 ("My cousin is very keen ______ collecting stamps.", "on", ["in", "at", "of"]),
]),
WF([
 ("Many people are worried about the ______ of wild animals.", "disappearance", ["disappear", "disappeared", "disappearing"]),
 ("Our teacher is always ______ when we make mistakes.", "patient", ["patience", "patiently", "impatience"]),
 ("Smartphones have become very ______ among teenagers.", "popular", ["popularity", "popularly", "popularise"]),
]),
ERR([
 ("Neither of the {two} students {have} {finished} the test {yet}.", 1, "has"),
 ("I'm looking forward {to} {meet} you {at} the airport {next} week.", 1, "meeting"),
 ("{Despite} it rained {heavily}, {we} still {went} to school.", 0, "Although"),
]),
SIGN([
 ("PLEASE DO NOT FEED<br>THE ANIMALS", "Where would you probably see this sign?", "At a zoo", ["In a bank", "In a library", "At a petrol station"]),
 ("SALE! 30% OFF<br>ALL SCHOOL BAGS<br>This week only", "What does this notice mean?", "School bags are cheaper than usual this week.", ["All school bags cost 30,000 dong.", "School bags are free this week.", "The shop will close this week."]),
 ("SILENCE PLEASE<br>EXAM IN PROGRESS", "What does this sign ask people to do?", "Be quiet because students are taking an exam.", ["Talk to the students.", "Go into the room.", "Take the exam now."]),
]),
CLOZE("""Volunteering is a great way for teenagers to help their community. There are many [] of volunteer work, such as teaching children, cleaning beaches or visiting old people. When you volunteer, you not only help others but also [] new skills. For example, you may learn how to work in a team and how to [] problems. Volunteering also helps you make new friends [] share the same interests. Most importantly, it makes you feel happy and useful. If you want to start, you can [] a volunteer club at your school or in your neighbourhood.""",
[("kinds", ["ways", "parts", "pieces"]),
 ("learn", ["teach", "know", "study about"]),
 ("solve", ["solution", "solving", "solved"]),
 ("who", ["which", "whose", "what"]),
 ("join", ["attend to", "take", "become"])]),
READ("""Everyone knows that breakfast is important, but many teenagers skip it. Some say they are not hungry in the morning, while others don't have enough time before school.
Studies show that students who eat breakfast do better at school. Breakfast gives the brain energy, so students can concentrate better in class. Students who skip breakfast often feel tired and are more likely to eat unhealthy snacks later in the day.
A good breakfast does not need to take a long time to prepare. A bowl of noodle soup, a piece of bread with an egg, or a glass of milk with some fruit are all healthy choices. Doctors advise that breakfast should include some protein, such as eggs, milk or meat, and some fruit or vegetables. Try to avoid sugary drinks and fried food in the morning.""",
[("Why do some teenagers skip breakfast?", "They don't have enough time.", ["They want to eat snacks.", "Their parents don't cook.", "They don't like eggs."]),
 ("According to paragraph 2, breakfast helps students ______.", "concentrate better in class", ["sleep better at night", "grow taller", "make more friends"]),
 ("The word \"skip\" in paragraph 1 is closest in meaning to ______.", "miss", ["cook", "enjoy", "buy"]),
 ("Which of the following is NOT given as an example of a healthy breakfast?", "A sugary drink and fried chicken", ["A bowl of noodle soup", "Bread with an egg", "Milk with some fruit"]),
 ("Doctors advise that breakfast should include ______.", "protein and fruit or vegetables", ["only fruit", "fried food", "sugary drinks"]),
 ("What is the purpose of the passage?", "To explain why breakfast is important", ["To advertise a new restaurant", "To tell a story about a student", "To teach how to cook noodle soup"]),
]),
CB([
 ("The test was very difficult. Nobody could finish it.", "The test was so difficult that nobody could finish it.", ["The test was such difficult that nobody could finish it.", "The test was difficult enough for nobody to finish it.", "Although the test was difficult, nobody could finish it."]),
 ("He is a famous singer. His songs are loved by young people.", "He is a famous singer whose songs are loved by young people.", ["He is a famous singer who songs are loved by young people.", "He is a famous singer which songs are loved by young people.", "He is a famous singer whom his songs are loved by young people."]),
 ("You must work harder. Otherwise, you will fail.", "If you don't work harder, you will fail.", ["If you work harder, you will fail.", "Unless you don't work harder, you will fail.", "If you didn't work harder, you would pass."]),
]),
TR([
 ("It's two years since I last saw her.", "I haven't seen her for two years.", ["I saw her for two years.", "I have seen her for two years.", "I didn't see her two years ago."]),
 ("\"You should drink more water,\" the doctor said to me.", "The doctor advised me to drink more water.", ["The doctor advised me drinking more water.", "The doctor told me don't drink water.", "The doctor asked me if I drank water."]),
 ("Ba plays the piano better than Nam.", "Nam doesn't play the piano as well as Ba.", ["Nam plays the piano better than Ba.", "Ba doesn't play the piano as well as Nam.", "Nam plays the piano as well as Ba."]),
]),
RO([
 ["Good morning. Hoa Binh Hotel. How can I help you?", "Hello. I'd like to book a room for two nights, please.", "Certainly. When will you arrive?", "Next Friday.", "OK. Could I have your name, please?"],
 ["Plastic bags are very convenient.", "However, they take hundreds of years to break down.", "Many of them end up in the ocean and kill sea animals.", "Therefore, we should use cloth bags when we go shopping."],
 ["Dear Phuong,", "Thank you very much for the lovely birthday present.", "I've always wanted a book about space.", "I've already read the first two chapters, and they're really interesting.", "Love, Thao"],
 ["Kim Lien is a village in Nghe An Province.", "It is the hometown of President Ho Chi Minh.", "His childhood house is made of bamboo and has a thatched roof.", "Every year, many people come here to learn about his early life."],
]),
]
