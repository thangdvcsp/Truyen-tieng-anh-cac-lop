from lib import *
PARTS = [
G([
 ("My grandparents ______ in the countryside. They don't like city life.", "live", ["lives", "are living now", "lived"]),
 ("Nam broke his leg while he ______ football.", "was playing", ["played", "plays", "has played"]),
 ("The Internet ______ the way we communicate.", "has changed", ["changes", "is changing to", "had changed"]),
 ("These cakes ______ by my grandmother this morning.", "were made", ["made", "are making", "have made"]),
 ("If you don't water the plants, they ______.", "will die", ["die out", "would die", "died"]),
 ("My friend said that she ______ me the book the next day.", "would give", ["will give", "gives", "has given"]),
 ("The girl ______ I sit next to in class is very clever.", "who", ["which", "whose", "where"]),
 ("I'm used to ______ to school by bike.", "going", ["go", "went", "to go"]),
 ("______ the traffic was heavy, we arrived on time.", "Although", ["Because", "Despite", "So"]),
 ("Ho Chi Minh City is ______ city in Viet Nam.", "the largest", ["larger", "the larger", "largest"]),
 ("I'd like ______ orange juice, please.", "some", ["a", "many", "an"]),
 ("Can you ______ the meaning of this word in the dictionary?", "look up", ["look after", "look like", "look forward"]),
]),
ERR([
 ("I {have been} {waiting} here {since} {an hour}.", 2, "for"),
 ("Each of the {students} {have} {to wear} a uniform {on} Mondays.", 1, "has"),
 ("The film was {so} {bored} that we {left} {before} the end.", 1, "boring"),
]),
COMM([
 ("Ngoc: \"How was your weekend?\" – Bich: \"______\"", "It was great. I went to the beach.", ["I'll go shopping.", "It's on Saturday.", "Two days."]),
 ("Customer: \"Excuse me, this soup is cold.\" – Waiter: \"______\"", "I'm so sorry. I'll bring you another one.", ["Enjoy your meal!", "You're welcome.", "It's delicious, isn't it?"]),
]),
SIGN([
 ("NO PARKING<br>in front of the gate", "What does the sign mean?", "You must not leave your car or motorbike in front of the gate.", ["You can park in front of the gate.", "Cars are sold here.", "The gate is always closed."]),
 ("School trip to Hue: 15–17 May<br>Pay 1,200,000 VND to your class teacher by 30 April.", "What must students do before 30 April?", "Pay for the trip", ["Go to Hue", "Write about Hue", "Meet the headmaster in Hue"]),
]),
CLOZE("""Electric cars are becoming more and more popular around the world. Unlike normal cars, they don't use petrol, so they don't [] harmful gases into the air. They are also very quiet and cheap to run. In Viet Nam, the first electric cars [] produced in 2021. Since then, more and more people have bought them. However, electric cars still have some []. For example, they are expensive to buy, and there are not many charging stations [] the country. It also takes several hours to charge the battery fully. Experts believe that these problems will be [] in the near future.""",
[("give off", ["take off", "put on", "turn up"]),
 ("were", ["are", "have", "had"]),
 ("disadvantages", ["advantages", "benefits", "strengths"]),
 ("across", ["among", "between", "through of"]),
 ("solved", ["solution", "solving", "solve"])]),
READ("""Bamboo is often called "the green gold" of Viet Nam. It grows very fast — some kinds can grow up to one metre in a single day. Because it grows so quickly and needs little water, bamboo is good for the environment.
For centuries, Vietnamese people have used bamboo in their daily lives. They use it to build houses, bridges and fences. They also make furniture, baskets, chopsticks and musical instruments from it. Young bamboo shoots are a popular food, especially in soups and stir-fries.
Today, bamboo is used in new ways. Some companies make toothbrushes, straws and even bicycles from bamboo instead of plastic. These products are popular with tourists and people who want to live a greener life. In Vietnamese culture, bamboo is also a symbol of strength and loyalty because it bends in the wind but never breaks.""",
[("Why is bamboo good for the environment?", "It grows fast and needs little water.", ["It is very expensive.", "It can be eaten.", "It never bends."]),
 ("How fast can some kinds of bamboo grow?", "Up to one metre a day", ["One metre a year", "Ten metres a day", "One centimetre a day"]),
 ("Which is NOT mentioned as something made from bamboo in paragraph 2?", "Toothbrushes", ["Baskets", "Chopsticks", "Bridges"]),
 ("The word \"These\" in paragraph 3 refers to ______.", "bamboo products", ["tourists", "companies", "plastic straws"]),
 ("Why is bamboo a symbol of strength?", "It bends in the wind but never breaks.", ["It grows very tall.", "It is used to make bicycles.", "It is very heavy."]),
 ("What is the passage mainly about?", "The uses and importance of bamboo", ["How to cook bamboo shoots", "Vietnamese traditional houses", "Plastic pollution in Viet Nam"]),
]),
SYN([
 ("OPPOSITE: Electric cars are very <u>quiet</u>.", "noisy", ["silent", "fast", "small"]),
]),
TR([
 ("I last wrote to my pen friend in March.", "I haven't written to my pen friend since March.", ["I have written to my pen friend since March.", "I wrote to my pen friend for March.", "I didn't write to my pen friend until March."]),
 ("They grow coffee in the Central Highlands.", "Coffee is grown in the Central Highlands.", ["Coffee grows them in the Central Highlands.", "Coffee is growing in the Central Highlands.", "The Central Highlands are grown coffee."]),
 ("\"Please don't make so much noise,\" Mum said to us.", "Mum asked us not to make so much noise.", ["Mum asked us to make so much noise.", "Mum asked us why we made so much noise.", "Mum said us not make so much noise."]),
 ("Lan is shorter than her sister.", "Lan's sister is taller than her.", ["Lan's sister is shorter than her.", "Lan is as tall as her sister.", "Lan is taller than her sister."]),
]),
CB([
 ("We missed the train. We got up late.", "We missed the train because we got up late.", ["We missed the train although we got up late.", "We got up late because we missed the train.", "We got up late, but we missed the train."]),
 ("He is a famous footballer. Everyone knows him.", "He is such a famous footballer that everyone knows him.", ["He is so a famous footballer that everyone knows him.", "He is too famous footballer for everyone to know.", "He is famous enough footballer that everyone knows him."]),
]),
RO([
 ["Hi, Linh. What are you reading?", "It's a book about the history of Viet Nam.", "Is it interesting?", "Yes, very. You can borrow it when I've finished.", "Thanks a lot!"],
 ["Learning to swim is very important for children.", "Every year, many children in Viet Nam drown in rivers and ponds.", "If they know how to swim, they can save themselves.", "Therefore, all schools should teach swimming."],
 ["Dear Hai,", "Thanks for inviting me to your birthday party on Saturday.", "Unfortunately, I can't come because I have to visit my grandparents.", "I hope you have a great time.", "Best wishes, Long"],
]),
]
