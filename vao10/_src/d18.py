from lib import *
PARTS = [
G([
 ("It's 10 p.m. and Lan ______ still ______ her homework.", "is / doing", ["does / do", "has / done", "did / do"]),
 ("Two years ago, my family ______ to Bac Ninh.", "moved", ["has moved", "moves", "was moving"]),
 ("How many times ______ you ______ Ha Long Bay?", "have / visited", ["did / visited", "do / visit", "are / visiting"]),
 ("A new school ______ in our village next year.", "will be built", ["will build", "builds", "is built by"]),
 ("If I won the lottery, I ______ a big house for my parents.", "would buy", ["will buy", "buy", "bought"]),
 ("The teacher asked us ______ we had finished the exercise.", "whether", ["that", "what", "who"]),
 ("This is the restaurant ______ serves the best pho in town.", "which", ["where", "who", "what"]),
 ("Would you mind ______ me your notes?", "lending", ["to lend", "lend", "lent"]),
 ("I'll wait here ______ you come back.", "until", ["since", "while", "before of"]),
 ("Cycling is ______ than driving for short distances.", "healthier", ["healthy", "more healthier", "healthiest"]),
 ("The children were excited ______ going to the zoo.", "about", ["at", "for", "on"]),
 ("Thu ______ her mother; they both have big brown eyes.", "takes after", ["looks after", "takes off", "looks for"]),
 ("Let's not go out tonight, ______?", "shall we", ["will we", "do we", "don't we"]),
]),
WF([
 ("He is a very ______ driver. He never drives fast.", "careful", ["carefully", "care", "carelessly"]),
 ("We were surprised by the ______ of the local people.", "friendliness", ["friendly", "friend", "unfriendly"]),
 ("Learning a foreign language requires a lot of ______.", "patience", ["patient", "patiently", "impatient"]),
]),
COMM([
 ("Ha: \"I'm thinking of studying abroad.\" – Lan: \"______\"", "That's a great idea! Where?", ["Me neither.", "I don't think you are.", "No, you aren't."]),
 ("Teacher: \"Could you be quiet, please?\" – Students: \"______\"", "Sorry, Miss.", ["Yes, we could.", "That's fine.", "Not at all."]),
]),
CLOZE("""My name is Phong, and I'm a Grade 9 student. Last month, I took part in a 3-day homestay programme in a Thai village in Mai Chau. I stayed with a local family in a traditional stilt house. The house was [] of wood and bamboo. Every morning, I got up early to help my host family [] the chickens and pick vegetables in the garden. In the afternoon, I learnt how to weave cloth, [] was more difficult than I expected. In the evening, we sat around the fire, ate sticky rice and listened to the grandfather's stories. The family was very [] and treated me like a son. I learnt a lot about the Thai people's way of life. I will never [] this wonderful experience.""",
[("made", ["done", "produced", "invented"]),
 ("feed", ["food", "eat", "fed"]),
 ("which", ["what", "who", "that"]),
 ("hospitable", ["hospital", "hospitality", "hospitably"]),
 ("forget", ["remember", "remind", "lose"])]),
READ("""Have you ever felt nervous before an exam? Exam stress is very common among students. A little stress can be good because it makes you work harder. However, too much stress can make you feel sick, sleep badly and forget what you have learnt.
Here are some tips to deal with exam stress. First, make a study plan and start revising early. Don't leave everything until the night before the exam. Second, take short breaks while studying. Experts suggest studying for 45 minutes and then resting for 10 minutes. Third, eat healthy food and get enough sleep. Your brain needs energy to work well.
On the day of the exam, arrive early and take a few deep breaths before you start. Read the questions carefully and do the easy ones first. Remember, an exam is not the end of the world. Do your best and stay positive.""",
[("According to the passage, a little stress can ______.", "make you work harder", ["make you sick", "make you forget things", "help you sleep"]),
 ("What is the first tip?", "Make a study plan and start early.", ["Eat healthy food.", "Study all night before the exam.", "Take deep breaths."]),
 ("How long should you study before taking a break?", "45 minutes", ["10 minutes", "2 hours", "All night"]),
 ("The word \"revising\" in paragraph 2 is closest in meaning to ______.", "studying again", ["sleeping", "relaxing", "writing a letter"]),
 ("What should you do first in the exam?", "Do the easy questions", ["Do the hardest questions", "Leave the room", "Talk to your friends"]),
 ("What is the writer's main purpose?", "To give advice on dealing with exam stress", ["To explain why exams are useless", "To describe a difficult exam", "To advertise a study course"]),
]),
SYN([
 ("CLOSEST: Too much stress can make you <u>sleep badly</u>.", "not sleep well", ["sleep a lot", "sleep early", "fall asleep quickly"]),
 ("OPPOSITE: Remember to stay <u>positive</u> during the exam.", "negative", ["calm", "happy", "careful"]),
]),
CB([
 ("I want to pass the exam. I study hard every day.", "I study hard every day so that I can pass the exam.", ["I study hard every day although I want to pass the exam.", "I study hard every day so as I can pass the exam.", "I study hard every day because of passing the exam."]),
 ("Ms Hoa is our new teacher. Her husband is a doctor.", "Ms Hoa, whose husband is a doctor, is our new teacher.", ["Ms Hoa, who husband is a doctor, is our new teacher.", "Ms Hoa, that her husband is a doctor, is our new teacher.", "Ms Hoa, whom husband is a doctor, is our new teacher."]),
]),
TR([
 ("Hung can't speak Japanese.", "Hung is unable to speak Japanese.", ["Hung is able to speak Japanese.", "Hung can speak Japanese well.", "Hung doesn't want to speak Japanese."]),
 ("She has never been to London before.", "This is the first time she has been to London.", ["She went to London last year.", "She has been to London many times.", "This is the last time she goes to London."]),
 ("\"Where is the nearest hospital?\" the tourist asked me.", "The tourist asked me where the nearest hospital was.", ["The tourist asked me where was the nearest hospital.", "The tourist asked me where is the nearest hospital.", "The tourist asked me if the hospital was near."]),
 ("He is not strong enough to lift that box.", "He is too weak to lift that box.", ["He is strong enough to lift that box.", "He is so strong that he can lift that box.", "He is too strong to lift that box."]),
]),
RO([
 ["Good morning, doctor.", "Good morning. What's the matter?", "I've got a sore throat and a cough.", "How long have you had them?", "Since last Monday."],
 ["Traffic jams are a big problem in big cities.", "One reason is that there are too many private vehicles.", "Another reason is that many roads are too narrow.", "To solve this problem, the government should improve public transport."],
 ["Dear Ms Mai,", "My name is Hoang, and I'm in class 9A.", "I'd like to join the school's English club this year.", "Could you tell me when and where the club meets?", "Thank you, Hoang"],
]),
]
