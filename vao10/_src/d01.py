from lib import *
PARTS = [
G([
 ("Look! The children ______ football in the schoolyard now.", "are playing", ["play", "played", "have played"]),
 ("My uncle ______ in this factory since he left school.", "has worked", ["works", "worked", "is working"]),
 ("If it rains tomorrow, we ______ the picnic.", "will cancel", ["cancelled", "would cancel", "cancel"]),
 ("The bridge ______ in 2015 by a Japanese company.", "was built", ["built", "is built", "has built"]),
 ("Lan asked me where I ______ the day before.", "had gone", ["go", "have gone", "will go"]),
 ("The man ______ car was stolen called the police.", "whose", ["who", "which", "whom"]),
 ("I wish I ______ how to play the guitar.", "knew", ["know", "will know", "am knowing"]),
 ("She is not used to ______ up so early.", "getting", ["get", "got", "to get"]),
 ("______ it was very cold, the children still went swimming.", "Although", ["Because", "Despite", "So"]),
 ("You'd better ______ your teeth before going to bed.", "brush", ["brushing", "to brush", "brushed"]),
 ("We are looking forward ______ you at the party.", "to seeing", ["see", "to see", "seeing"]),
 ("Please turn ______ the lights when you leave the room.", "off", ["on", "up", "in"]),
]),
COMM([
 ("Mai: \"Would you like some more cake?\" – Nam: \"______\"", "No, thanks. I'm full.", ["Yes, I do.", "I like it very much.", "You're welcome."]),
 ("Tom: \"I've passed my driving test!\" – Linda: \"______\"", "Congratulations!", ["Good luck!", "Never mind.", "That's a pity."]),
]),
TR([
 ("This is the first time I have eaten sushi.", "I have never eaten sushi before.", ["I ate sushi for the first time last year.", "I have eaten sushi many times.", "This is the last time I eat sushi."]),
 ("\"Don't touch the hot pan,\" Mum said to me.", "Mum told me not to touch the hot pan.", ["Mum told me to touch the hot pan.", "Mum asked me why I touched the hot pan.", "Mum said me not touch the hot pan."]),
 ("He is too young to drive a car.", "He is not old enough to drive a car.", ["He is old enough to drive a car.", "He is so young that he can drive a car.", "He is young but he can drive a car."]),
 ("Peter runs faster than John.", "John doesn't run as fast as Peter.", ["John runs as fast as Peter.", "Peter doesn't run as fast as John.", "John runs faster than Peter."]),
 ("It's a pity I can't speak French.", "I wish I could speak French.", ["I wish I can speak French.", "I wish I couldn't speak French.", "I'm glad I can speak French."]),
]),
RO([
 ["Dear Linh,", "Thank you for your letter. I'm glad to hear that you are well.", "I'm writing to tell you about my trip to Da Lat last week.", "It was cool there, and we visited many beautiful flower gardens.", "Write back soon and tell me about your holiday."],
 ["Many teenagers spend too much time on their phones.", "As a result, they often go to bed very late.", "This makes them tired and sleepy at school the next day.", "Therefore, they should put their phones away at least an hour before bedtime."],
 ["Hi, Minh. Are you free this Saturday?", "Yes, I am. Why?", "There's a book fair in the city centre. Would you like to go with me?", "Sounds great! What time shall we meet?", "Let's meet at 8 a.m. at the bus stop."],
 ["Sơn Đoòng is the largest cave in the world.", "It was discovered by a local man in 1991.", "However, nobody went inside it until 2009.", "Today, only a small number of tourists can visit it each year to protect the cave."],
]),
CLOZE("""Tết is the most important festival in Viet Nam. Before Tết, people often clean and [] their houses. They also buy new clothes and make bánh chưng, a kind of square cake [] from sticky rice, pork and green beans. On New Year's Eve, family members gather to say goodbye to the [] year. On the first day of Tết, children wear new clothes and wish their grandparents a long and [] life. In return, they [] lucky money in red envelopes. Many people also go to the pagoda to pray [] good luck.""",
[("decorate", ["decoration", "decorative", "decorator"]),
 ("made", ["making", "make", "makes"]),
 ("old", ["older", "oldest", "olden"]),
 ("healthy", ["health", "healthily", "healthier"]),
 ("receive", ["give", "send", "lend"]),
 ("for", ["with", "to", "about"])]),
READ("""Have you ever thought about where your old phone goes when you throw it away? Every year, people around the world throw away about 50 million tonnes of electronic waste, or "e-waste". This includes old phones, computers, televisions and batteries. Only about 20 percent of it is recycled properly.
E-waste is dangerous because it contains harmful chemicals such as lead and mercury. When it is buried or burned, these chemicals can get into the soil, water and air. They can cause serious health problems, especially for children.
However, e-waste can also be valuable. Old phones contain small amounts of gold, silver and copper. In some countries, companies collect old devices, take them apart and reuse the metals. Experts say that if we recycle one million phones, we can get about 24 kilograms of gold.
So what can teenagers do? First, keep your devices longer instead of buying a new one every year. Second, give your old phone to a family member or sell it. Finally, never throw batteries into the normal rubbish bin; take them to a collection point instead.""",
[("What is the passage mainly about?", "Electronic waste and how to deal with it", ["How to buy a cheap phone", "The history of mobile phones", "Gold mining in different countries"]),
 ("About how much e-waste is recycled properly?", "20 percent", ["50 percent", "24 percent", "all of it"]),
 ("According to paragraph 2, e-waste is dangerous because ______.", "it contains harmful chemicals", ["it is very heavy", "it is very expensive", "it is made of gold"]),
 ("The word \"valuable\" in paragraph 3 is closest in meaning to ______.", "worth a lot of money", ["very dirty", "easy to break", "difficult to find"]),
 ("The word \"them\" in paragraph 3 refers to ______.", "old devices", ["companies", "countries", "metals"]),
 ("Which of the following is NOT advised for teenagers?", "Buy a new phone every year", ["Keep devices longer", "Give old phones to family members", "Take batteries to a collection point"]),
 ("Which of the following is TRUE according to the passage?", "Recycling one million phones can produce about 24 kg of gold.", ["E-waste is only a problem in rich countries.", "Burning e-waste is the safest way to get rid of it.", "Batteries can be put into normal rubbish bins."]),
]),
SYN([
 ("CLOSEST: The new library is <u>enormous</u>; it has five floors.", "very big", ["very old", "very small", "very quiet"]),
 ("CLOSEST: Please <u>look after</u> my cat while I'm away.", "take care of", ["look for", "look at", "look up"]),
 ("OPPOSITE: The streets in the old town are always <u>crowded</u> at weekends.", "empty", ["busy", "noisy", "full"]),
 ("OPPOSITE: Our team <u>won</u> the final match last Sunday.", "lost", ["played", "watched", "beat"]),
]),
]
