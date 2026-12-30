from lib import *
PARTS = [
G([
 ("I ______ my keys. I can't find them anywhere.", "have lost", ["lose", "was losing", "am losing"]),
 ("While Mum was cooking, Dad ______ the garden.", "was watering", ["watered", "waters", "has watered"]),
 ("The thief ______ by the police last night.", "was caught", ["caught", "has caught", "is caught"]),
 ("If she had taken a taxi, she ______ late.", "wouldn't have been", ["wouldn't be", "won't be", "isn't"]),
 ("The boy asked his father how far it ______ to the beach.", "was", ["is it", "was it", "does"]),
 ("Do you know the reason ______ he left early?", "why", ["which", "where", "when"]),
 ("My parents want me ______ a doctor.", "to become", ["become", "becoming", "became"]),
 ("Hoa speaks English ______ than her brother.", "more fluently", ["fluently", "more fluent", "most fluently"]),
 ("Don't worry ______ the test. You'll do well.", "about", ["for", "at", "with"]),
 ("They ______ the old cinema and built a shopping centre.", "pulled down", ["pulled up", "put up", "turned off"]),
]),
WF([
 ("Smoking is ______ to your health.", "harmful", ["harm", "harmless", "harmfully"]),
 ("We were impressed by the ______ of the old temple.", "beauty", ["beautiful", "beautify", "beautifully"]),
]),
ERR([
 ("My brother {is} {fond} {of} {play} chess.", 3, "playing"),
 ("The {weather} {was} so {nice} that we {decide} to go out.", 3, "decided"),
]),
COMM([
 ("Hai: \"Do you mind if I open the window?\" – Thu: \"______\"", "Not at all. It's hot in here.", ["Yes, I don't mind.", "No, you can't.", "Yes, please do."]),
 ("Mai: \"What does your brother look like?\" – Lan: \"______\"", "He's tall and has short black hair.", ["He likes football.", "He's very kind.", "He's a doctor."]),
]),
SIGN([
 ("Please switch off your phone<br>during the performance.", "Where would you probably see this notice?", "In a theatre", ["In a phone shop", "At a bus stop", "In a kitchen"]),
 ("Summer English Club<br>Every Tuesday & Thursday, 4–5 p.m.<br>Room 12 · Free for Grade 9 students", "Which is TRUE?", "Grade 9 students don't have to pay.", ["The club meets every day.", "The club lasts two hours.", "The club meets in the morning."]),
]),
CLOZE("""Hang Son Doong in Quang Binh Province is the largest cave in the world. It was first discovered [] a local man named Ho Khanh in 1991, but it wasn't explored until 2009. The cave is about 9 kilometres long, and some parts are [] enough to hold a 40-storey building. Inside the cave, there is a jungle with trees up to 30 metres tall, and even a river. Only a small number of tourists are [] to visit each year. A trip into the cave lasts four days and costs about 3,000 US dollars. Visitors must be very fit [] they have to walk and climb for many hours every day. Many people say it is the most amazing experience of their [].""",
[("by", ["with", "from", "for"]),
 ("big", ["bigger", "bigly", "bigness"]),
 ("allowed", ["let", "made", "agreed"]),
 ("because", ["although", "so", "but"]),
 ("lives", ["life", "living", "alive"])]),
TEXTC("""Ten years ago, I was a shy boy who was afraid to speak in front of people. [] When I was in Grade 6, my teacher asked me to join the school's English speaking club. At first, I refused. [] My hands were shaking, and I forgot many words. But my teacher and friends encouraged me. []
Now I'm a confident student, and I have even won a prize in a speaking contest. I've learnt that we should never be afraid to try.""",
[("I didn't even dare to answer questions in class.", ["I loved talking to everyone at school.", "I was the president of my class.", "Everyone asked me to give speeches."]),
 ("Then I agreed to try, and my first speech was a disaster.", ["Then I left the club immediately.", "My first speech was perfect.", "I never spoke in the club."]),
 ("Little by little, I became more confident.", ["Little by little, I became shyer.", "Then I stopped going to school.", "I decided never to speak English again."]),
]),
READ("""Many teenagers dream of becoming famous on social media. They want to have thousands of followers and make money from posting videos. Some young people have become "influencers" and earn a lot of money by advertising products.
However, being an influencer is not as easy as it looks. Influencers have to create new content almost every day, and they often feel pressure to look perfect. Some of them receive unkind comments from strangers, which can make them feel sad and worried. In addition, very few influencers become really successful. Most of them earn little or no money.
Experts advise teenagers to focus on their studies and develop real skills. "Social media can be fun, but it should not be your only goal," says one teacher. "If you want to share your talents online, do it because you enjoy it, not because you want to be famous." """,
[("What do many teenagers dream of?", "Becoming famous on social media", ["Becoming teachers", "Studying abroad", "Making products"]),
 ("How do some influencers earn money?", "By advertising products", ["By writing books", "By teaching online", "By selling their phones"]),
 ("The word \"pressure\" in paragraph 2 is closest in meaning to ______.", "stress", ["happiness", "money", "time"]),
 ("Why do some influencers feel sad and worried?", "They receive unkind comments.", ["They have too much money.", "They don't have a phone.", "They can't make videos."]),
 ("According to paragraph 2, which is TRUE?", "Most influencers earn little or no money.", ["Being an influencer is very easy.", "All influencers are very rich.", "Influencers post videos once a year."]),
 ("What does the teacher advise?", "Share your talents online only if you enjoy it.", ["Stop using social media completely.", "Try to become famous as soon as possible.", "Post videos every day."]),
]),
TR([
 ("It was such a hot day that we stayed at home.", "The day was so hot that we stayed at home.", ["The day was too hot for us to stay at home.", "It was a hot day, but we stayed at home.", "Although it was a hot day, we stayed at home."]),
 ("It's impossible for me to finish this work today.", "I can't finish this work today.", ["I must finish this work today.", "I can finish this work today easily.", "I don't need to finish this work today."]),
 ("Somebody cleans the classroom every day.", "The classroom is cleaned every day.", ["The classroom cleans every day.", "The classroom was cleaned every day by somebody.", "Somebody is cleaned the classroom every day."]),
 ("I don't have time, so I can't help you.", "If I had time, I could help you.", ["If I have time, I can't help you.", "If I didn't have time, I could help you.", "Unless I had time, I could help you."]),
]),
CB([
 ("She sings well. She dances well too.", "She not only sings well but also dances well.", ["She sings well but she doesn't dance.", "She neither sings nor dances well.", "She either sings or dances well."]),
 ("I met a man yesterday. His son is a famous singer.", "I met a man yesterday whose son is a famous singer.", ["I met a man yesterday who son is a famous singer.", "I met a man yesterday which son is a famous singer.", "I met a man yesterday whom his son is a famous singer."]),
]),
RO([
 ["Hello, Kim. Are you going to the school concert on Friday?", "I'd like to, but I don't have a ticket.", "Don't worry. I have an extra one.", "Really? That's great! How much do I owe you?", "Nothing. It's a gift."],
 ["Ha Noi's Old Quarter has a history of over 1,000 years.", "Each of its streets used to sell a different product.", "For example, Hang Bac Street sold silver, and Hang Duong Street sold sugar.", "Today, many streets still keep their old names."],
]),
]
