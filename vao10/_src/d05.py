from lib import *
PARTS = [
G([
 ("Every summer my family ______ to the beach in Sam Son.", "goes", ["go", "is going", "has gone"]),
 ("I ______ my old friend Nam in the supermarket yesterday.", "met", ["have met", "meet", "was meeting"]),
 ("How long ______ English?", "have you studied", ["did you study", "do you study", "are you studying"]),
 ("Look at those black clouds! It ______ rain.", "is going to", ["will", "would", "is"]),
 ("The Mid-Autumn Festival ______ on the 15th day of the eighth lunar month.", "is held", ["holds", "is holding", "held"]),
 ("My mother made me ______ my room before going out.", "tidy", ["to tidy", "tidying", "tidied"]),
 ("If we ______ water, there won't be enough for the future.", "waste", ["will waste", "wasted", "would waste"]),
 ("He told me that he ______ ill the day before.", "had been", ["has been", "is", "will be"]),
 ("Lan is the girl ______ mother is a famous doctor.", "whose", ["who", "whom", "which"]),
 ("Neither my brother nor I ______ able to swim.", "am", ["are", "is", "be"]),
 ("I'm not sure ______ to do next.", "what", ["whether", "that", "which of"]),
 ("We'll have to ______ the meeting until next week because the manager is ill.", "put off", ["put on", "take off", "turn down"]),
]),
COMM([
 ("Linh: \"Could you lend me your pen?\" – Mai: \"______\"", "Sure. Here you are.", ["No, I couldn't.", "Yes, I lend.", "I'm fine, thanks."]),
 ("Khoa: \"I'm going to take the entrance exam tomorrow.\" – Thu: \"______\"", "Good luck!", ["Congratulations!", "Well done!", "Cheers!"]),
]),
TR([
 ("Mai is too short to reach the top shelf.", "Mai is not tall enough to reach the top shelf.", ["Mai is tall enough to reach the top shelf.", "Mai is so short that she can reach the top shelf.", "Mai is short, so she can reach the top shelf."]),
 ("They built this temple 300 years ago.", "This temple was built 300 years ago.", ["This temple built 300 years ago.", "This temple has been built since 300 years.", "They were built this temple 300 years ago."]),
 ("I'd prefer to stay at home rather than go out tonight.", "I'd rather stay at home than go out tonight.", ["I'd rather go out than stay at home tonight.", "I prefer going out to staying at home tonight.", "I don't want to stay at home tonight."]),
 ("\"Let's go to the museum,\" said Hung.", "Hung suggested going to the museum.", ["Hung suggested to go to the museum.", "Hung refused to go to the museum.", "Hung asked me where the museum was."]),
 ("You should not stay up late.", "It's not a good idea to stay up late.", ["It's necessary to stay up late.", "You must stay up late.", "Staying up late is good for you."]),
]),
RO([
 ["Hello, Hoa. Did you watch the football match last night?", "Yes, I did. It was really exciting!", "Who won?", "Viet Nam won 2–1 in the last minute.", "Wow! I'm sorry I missed it."],
 ["Many people think that playing video games is a waste of time.", "However, some games can actually be good for us.", "For example, puzzle games can improve our thinking skills.", "Still, we should not play for more than one hour a day."],
 ["Dear Mr Tan,", "I am writing to say thank you for your English lessons this year.", "Thanks to your help, I have become more confident when I speak English.", "I hope you will have a happy and healthy new year.", "Your student, Nguyen Lan"],
 ["Phong Nha – Ke Bang is a national park in Quang Binh Province.", "It became a World Heritage Site in 2003.", "The park is famous for its hundreds of caves and underground rivers.", "Every year, it attracts thousands of visitors from all over the world."],
]),
CLOZE("""Ao dai is the traditional dress of Vietnamese women. It [] of a long silk tunic with slits on both sides, worn over loose trousers. In the past, both men and women wore ao dai. Today, women usually wear it on special [] such as weddings and Tet. Many schools in Viet Nam also ask female students to wear white ao dai [] Mondays. Fashion designers have changed the ao dai in many ways. Some have added [] patterns, while others use new materials. However, it is still [] as a symbol of Vietnamese culture and beauty. Many foreign tourists buy an ao dai [] a souvenir.""",
[("consists", ["contains", "includes", "makes"]),
 ("occasions", ["events of", "times of", "holidays of"]),
 ("on", ["in", "at", "for"]),
 ("modern", ["modernise", "modernly", "modernity"]),
 ("seen", ["looked", "watched", "showed"]),
 ("as", ["like", "for being", "to"])]),
READ("""Have you ever heard of a "car-free day"? On this day, people in a city are asked not to use their cars or motorbikes. Instead, they walk, cycle or take public transport. The idea started in Europe in the 1990s, and today hundreds of cities around the world take part.
In Ha Noi, a car-free day was first organised in 2016 around Hoan Kiem Lake. The streets were closed to traffic, and people enjoyed walking, cycling and playing traditional games. Many families said the air was fresher and the streets were much quieter.
Supporters say car-free days remind people about the problems of traffic jams and air pollution. They also encourage people to use greener ways of travelling. However, some shop owners complain that they lose customers on these days because people cannot drive to their shops.
Whether you like it or not, a car-free day makes us think about how we can make our cities better places to live.""",
[("Where did the idea of car-free days start?", "In Europe", ["In Ha Noi", "In Asia", "In America"]),
 ("What did people do around Hoan Kiem Lake on the car-free day?", "They walked, cycled and played games.", ["They drove their cars around the lake.", "They went shopping in big malls.", "They took part in a car race."]),
 ("The word \"fresher\" in paragraph 2 is opposite in meaning to ______.", "dirtier", ["cleaner", "cooler", "newer"]),
 ("According to supporters, car-free days ______.", "remind people about traffic and pollution problems", ["help shop owners get more customers", "make people buy new cars", "make the streets noisier"]),
 ("Why do some shop owners complain?", "They lose customers.", ["The air is too fresh.", "They have to close their shops.", "They must walk to work."]),
 ("The word \"They\" in paragraph 3 refers to ______.", "car-free days", ["supporters", "people", "shop owners"]),
 ("What is the writer's attitude in the last paragraph?", "Car-free days make us think about better cities.", ["Car-free days are a waste of time.", "All cities should ban cars forever.", "Shop owners are always right."]),
]),
SYN([
 ("CLOSEST: The village is <u>famous for</u> its silk.", "well known for", ["bad at", "afraid of", "different from"]),
 ("CLOSEST: Please <u>hand in</u> your homework before Friday.", "submit", ["copy", "finish", "forget"]),
 ("OPPOSITE: Prices in this market are quite <u>reasonable</u>.", "expensive", ["cheap", "fair", "low"]),
 ("OPPOSITE: My grandparents live in a <u>peaceful</u> village.", "noisy", ["quiet", "calm", "small"]),
]),
]
