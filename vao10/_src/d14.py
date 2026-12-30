from lib import *
PARTS = [
G([
 ("Nam usually ______ to school, but today he is going by bus.", "cycles", ["is cycling", "cycled", "has cycled"]),
 ("When we got to the cinema, the film ______ already ______.", "had / started", ["has / started", "was / starting", "did / start"]),
 ("Look! Somebody ______ a lot of rubbish on the beach.", "has left", ["leaves", "had left", "is leave"]),
 ("Rice ______ in many Asian countries.", "is grown", ["grows by", "is growing", "grew"]),
 ("What would you do if you ______ a famous singer in the street?", "saw", ["see", "will see", "had seen"]),
 ("He told me he ______ me the next day.", "would phone", ["will phone", "phones", "has phoned"]),
 ("Saturday is the day ______ I can get up late.", "when", ["which", "where", "what"]),
 ("Do you feel like ______ out for dinner tonight?", "going", ["to go", "go", "went"]),
 ("The film was very long. ______, it was quite interesting.", "However", ["Because", "Although", "Therefore"]),
 ("The weather today is not ______ hot as yesterday.", "as", ["so as", "than", "more"]),
 ("We had ______ wonderful time at ______ party last night.", "a / the", ["the / a", "an / the", "a / a"]),
]),
ERR([
 ("The children {were} {playing} in the garden {when} it {starts} to rain.", 3, "started"),
 ("This is {the} {most} {beautiful} beach I have {ever visit}.", 3, "ever visited"),
 ("Students {should} {to be} {encouraged} to read {more} books.", 1, "be"),
]),
COMM([
 ("Phuong: \"Could you tell me the time, please?\" – Man: \"______\"", "It's half past three.", ["It takes three hours.", "I'm sorry I'm late.", "Yes, I could."]),
 ("Mai: \"Bye. See you tomorrow!\" – Huong: \"______\"", "See you!", ["Nice to meet you!", "How do you do?", "Thank you!"]),
]),
SIGN([
 ("Please queue here.<br>Have your ticket ready.", "Where would you probably see this sign?", "At the entrance of a cinema", ["In a bedroom", "In a classroom", "In a kitchen"]),
 ("Lost: a small brown dog named Lucky.<br>If found, please call 0912 345 678.", "What is the purpose of this notice?", "To ask people to help find a dog", ["To sell a small dog", "To ask someone to look after a dog", "To give away free puppies"]),
]),
CLOZE("""When you travel to another country, it is important to learn about its customs. For example, in Japan, people bow when they [] each other, and you should take [] your shoes before entering someone's home. In Thailand, it is impolite to touch someone's head, [] the head is considered the most important part of the body. In many Western countries, people usually shake hands when they meet for the first time, and it is common to [] a tip in restaurants. Learning these customs will help you avoid [] other people and make your trip more enjoyable.""",
[("greet", ["great", "greeting", "greets"]),
 ("off", ["on", "up", "away from"]),
 ("because", ["but", "so", "although"]),
 ("leave", ["let", "take", "keep"]),
 ("offending", ["to offend", "offend", "offended"])]),
READ("""Nguyen Ngoc Ky was born in 1947 in Nam Dinh Province. When he was four, he became very ill and lost the use of both arms. As a child, he watched other children go to school and wished he could join them.
One day, he decided to teach himself to write with his feet. At first, it was extremely difficult. His toes hurt and the letters were very messy. But he practised every day. Finally, he was able to write beautifully, and his teacher allowed him to join the class.
Ky studied hard and became an excellent student. Later, he went to university and became a teacher. He has written many books and has spent his life encouraging young people to overcome difficulties. In Viet Nam, his story is used as an example of a strong will.""",
[("What happened to Ky when he was four?", "He lost the use of his arms.", ["He started school.", "He moved to Nam Dinh.", "He wrote his first book."]),
 ("How did Ky learn to write?", "He taught himself to write with his feet.", ["His mother taught him with a computer.", "He learnt to write with his mouth.", "A doctor helped him use his arms again."]),
 ("The word \"messy\" in paragraph 2 is opposite in meaning to ______.", "neat", ["dirty", "large", "slow"]),
 ("What job did Ky do after university?", "A teacher", ["A doctor", "A farmer", "A writer only"]),
 ("Why is Ky's story famous in Viet Nam?", "It is an example of a strong will.", ["He was the first teacher in Nam Dinh.", "He was born in 1947.", "He was very rich."]),
 ("Which word best describes Ky?", "hard-working", ["careless", "lazy", "unlucky"]),
]),
SYN([
 ("CLOSEST: You should <u>take off</u> your shoes before entering the house.", "remove", ["wear", "clean", "buy"]),
 ("OPPOSITE: It is <u>impolite</u> to point at people.", "polite", ["rude", "funny", "normal"]),
]),
TR([
 ("Peter is the fastest runner in the team.", "No one in the team runs as fast as Peter.", ["Everyone in the team runs faster than Peter.", "Peter runs as slowly as everyone in the team.", "No one in the team runs slower than Peter."]),
 ("They are going to build a new bridge here.", "A new bridge is going to be built here.", ["A new bridge is going to build here.", "A new bridge was built here.", "They are going to be built a new bridge here."]),
 ("\"Can you help me carry this box?\" Mai asked Tuan.", "Mai asked Tuan to help her carry that box.", ["Mai asked Tuan can he help her.", "Mai told Tuan she would carry the box.", "Mai asked Tuan if she could help him."]),
 ("I'm sorry that I can't come to your party.", "I wish I could come to your party.", ["I wish I can come to your party.", "I wish I couldn't come to your party.", "I'm happy I can't come to your party."]),
]),
CB([
 ("He ran fast. He couldn't catch the bus.", "Although he ran fast, he couldn't catch the bus.", ["Because he ran fast, he couldn't catch the bus.", "He ran fast, so he couldn't catch the bus.", "He ran so fast that he couldn't catch the bus."]),
 ("Lan lives in a house. It has a beautiful garden.", "Lan lives in a house which has a beautiful garden.", ["Lan lives in a house who has a beautiful garden.", "Lan lives in a house where has a beautiful garden.", "Lan lives in a house which it has a beautiful garden."]),
]),
RO([
 ["Hello, I'd like to buy a ticket to Hue, please.", "Single or return?", "Return, please. How much is it?", "It's 600,000 dong.", "Here you are."],
 ["Our school is going to hold a sports day next month.", "There will be many events, such as running, football and tug of war.", "Every student can take part in at least one event.", "The winners will get medals and certificates."],
 ["Dear Linh,", "I'm writing to invite you to my school's music show.", "It will take place on Friday evening at 7 p.m. in the school hall.", "I'm going to play the guitar, so I hope you can come and support me.", "Love, Trang"],
]),
]
