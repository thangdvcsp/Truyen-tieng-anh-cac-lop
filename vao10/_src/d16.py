from lib import *
PARTS = [
G([
 ("My little brother ______ afraid of the dark.", "is", ["are", "be", "being"]),
 ("Alexander Graham Bell ______ the telephone in 1876.", "invented", ["has invented", "invents", "had been inventing"]),
 ("______ you ever ______ a camel?", "Have / ridden", ["Did / ride", "Do / ride", "Had / rode"]),
 ("Many trees ______ down in the storm last night.", "were blown", ["blew", "are blown", "have blown"]),
 ("Ann would be healthier if she ______ more exercise.", "did", ["does", "will do", "has done"]),
 ("He wanted to know ______ I had ever been to Singapore.", "if", ["that", "what", "which"]),
 ("We visited the town ______ my mother grew up.", "where", ["which", "when", "whose"]),
 ("Don't forget ______ your grandmother on her birthday.", "to call", ["calling", "call", "called"]),
 ("We should save water ______ there will be enough for everyone.", "so that", ["so as to", "in order to", "because"]),
 ("Trang is ______ student in our class.", "the youngest", ["younger", "the younger", "youngest"]),
 ("There are ______ people at the beach today because it's raining.", "few", ["little", "much", "a lot"]),
 ("Please ______ the form and give it back to me.", "fill in", ["fill up", "turn in", "pick up"]),
]),
COMM([
 ("Hoa: \"I'm going to Ha Noi next week.\" – Lien: \"______\"", "Have a nice trip!", ["Good job!", "Same to you!", "Well done!"]),
 ("Tam: \"I've lost my favourite pen.\" – Ngan: \"______\"", "Oh, I'm sorry to hear that.", ["Congratulations!", "That's great!", "You're welcome."]),
 ("Quan: \"How about going for a picnic this Sunday?\" – Trung: \"______\"", "That sounds great!", ["Yes, I am.", "No, thanks. I'm full.", "I went last week."]),
]),
TEXTC("""Many people believe that money can buy happiness. [] For example, people with enough money don't have to worry about food, housing or medical bills.
However, studies show that after people have enough to meet their basic needs, more money doesn't make them much happier. [] Spending time with family and friends, helping others and doing things we love are much more important.
Interestingly, people who spend money on others often feel happier than those who spend it on themselves. []
So, can money buy happiness? [] What really matters is how we use it.""",
[("It is true that money can make life easier.", ["Money is never useful in our lives.", "Poor people never worry about anything.", "Rich people always have bad health."]),
 ("Other things make us happier than money.", ["Money is the only thing that makes us happy.", "People should work all day and night.", "Studies show money is everything."]),
 ("Buying a small gift for a friend can bring us more joy than buying something for ourselves.", ["Buying gifts for others makes us sad.", "We should never spend money on friends.", "People who help others are always poor."]),
 ("The answer is: only a little.", ["The answer is: yes, completely.", "The answer is: we must get rich.", "The answer is: money is bad."]),
]),
READ("""Ms Hanh, a 45-year-old woman in Hai Phong, has a special hobby: she collects old radios. In her small house, there are more than 300 radios from different countries. The oldest one was made in France in 1930.
Ms Hanh started collecting radios 20 years ago after her father died. "My father loved listening to the radio. When I see these radios, I remember him," she says. She buys radios at flea markets or from people who want to throw them away. Many of them are broken, so she has learnt to repair them herself.
Now, most of her radios still work. Every weekend, students from nearby schools come to see her collection. She tells them about the history of radio and how people used to get news before the Internet.""",
[("How many radios does Ms Hanh have?", "More than 300", ["30", "1,930", "About 20"]),
 ("Where was her oldest radio made?", "In France", ["In Viet Nam", "In Hai Phong", "In China"]),
 ("Why did she start collecting radios?", "They remind her of her father.", ["She wanted to sell them.", "Her teacher asked her to.", "She needed a radio to listen to news."]),
 ("The word \"them\" in paragraph 2 refers to ______.", "radios", ["people", "flea markets", "her parents"]),
 ("What does Ms Hanh do when students visit her?", "She tells them about the history of radio.", ["She sells them radios.", "She teaches them to fix phones.", "She asks them to bring old radios."]),
], title='Reading comprehension A'),
READ("""Did you know that octopuses are among the cleverest animals in the sea? An octopus has a big brain and nine "mini-brains" — one in its head and one in each of its eight arms. This means each arm can taste, touch and even make some decisions on its own.
Octopuses are also masters of disguise. They can change the colour and texture of their skin in less than a second to hide from enemies. Some can even copy the shape of other animals, such as poisonous fish.
In aquariums, octopuses are famous for escaping. One octopus in New Zealand, called Inky, escaped from his tank at night, slid across the floor and went down a pipe back into the ocean.""",
[("How many brains does an octopus have in total?", "Nine", ["One", "Eight", "Two"]),
 ("What can each arm of an octopus do?", "Taste and touch things", ["See and hear", "Breathe air", "Change into a fish"]),
 ("Why do octopuses change the colour of their skin?", "To hide from enemies", ["To find a partner", "To keep warm", "To look beautiful"]),
 ("The word \"escaping\" in paragraph 3 is closest in meaning to ______.", "getting away", ["eating", "sleeping", "fighting"]),
 ("How did Inky get back to the ocean?", "Through a pipe", ["On a boat", "By swimming in a river", "A worker carried him"]),
], title='Reading comprehension B'),
TR([
 ("This is the first time I have flown in a plane.", "I have never flown in a plane before.", ["I have flown in a plane many times.", "I flew in a plane last year for the first time.", "I don't want to fly in a plane."]),
 ("People speak English all over the world.", "English is spoken all over the world.", ["English speaks all over the world.", "English is speaking all over the world.", "People are spoken English all over the world."]),
 ("\"What are you doing?\" Mum asked me.", "Mum asked me what I was doing.", ["Mum asked me what was I doing.", "Mum asked me what I am doing.", "Mum asked me what I did it."]),
 ("You should take a coat because it might rain.", "Take a coat in case it rains.", ["Take a coat unless it rains.", "Don't take a coat because it rains.", "Take a coat so it doesn't rain."]),
]),
CB([
 ("The girl is my classmate. She won the singing contest.", "The girl who won the singing contest is my classmate.", ["The girl whose won the singing contest is my classmate.", "The girl which won the singing contest is my classmate.", "The girl won the singing contest who is my classmate."]),
 ("I was very tired. I went to bed early.", "I was so tired that I went to bed early.", ["I was too tired to go to bed early.", "I was tired enough to go to bed late.", "Although I was tired, I went to bed early."]),
]),
SYN([
 ("CLOSEST: She learnt to <u>repair</u> the radios herself.", "fix", ["break", "buy", "sell"]),
 ("OPPOSITE: Most of her radios are <u>old</u>.", "modern", ["ancient", "broken", "cheap"]),
]),
RO([
 ["Can I help you?", "Yes. I'd like to return this book.", "Let me check... Oh, it's three days late.", "I'm sorry. I was ill last week.", "That's OK, but please return it on time next time."],
 ["Football is the most popular sport in the world.", "It is played in almost every country.", "The most famous competition is the World Cup, which is held every four years.", "Billions of people watch it on TV."],
 ["Dear Grandpa,", "How are you? I miss you very much.", "I've just finished my exams, and I think I did quite well.", "I'll come and visit you in the summer holiday.", "Love, Minh"],
]),
]
