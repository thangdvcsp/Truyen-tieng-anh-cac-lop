from lib import *
PARTS = [
G([
 ("My brother ______ a new job next Monday. Everything is arranged.", "is starting", ["starts to", "started", "has started"]),
 ("I ______ him since we left primary school.", "haven't seen", ["didn't see", "don't see", "wasn't seeing"]),
 ("At this time yesterday, we ______ in the sea.", "were swimming", ["swam", "are swimming", "have swum"]),
 ("This dish ______ with rice noodles, beef and herbs.", "is made", ["makes", "is making", "made by"]),
 ("If it ______ sunny tomorrow, we'll go to the beach.", "is", ["will be", "was", "would be"]),
 ("The tourist asked me where the museum ______.", "was", ["is it", "was it", "does"]),
 ("That's the boy ______ bike was stolen last week.", "whose", ["who", "whom", "which"]),
 ("I'd like ______ a cup of tea, please.", "to have", ["having", "have", "had"]),
 ("Linh didn't go to the party ______ she had a lot of homework.", "because", ["because of", "although", "so"]),
 ("Life in the countryside is ______ than life in the city.", "more peaceful", ["peacefuller", "most peaceful", "as peaceful"]),
 ("I need ______ information about the course before I decide.", "some more", ["a few", "many", "several"]),
 ("We have to ______ the noise from the street every night.", "put up with", ["put off", "come up with", "get on with"]),
]),
WF([
 ("We need to find a ______ to the problem of traffic jams.", "solution", ["solve", "solvable", "solving"]),
 ("The Japanese Covered Bridge is very ______ to tourists.", "attractive", ["attraction", "attract", "attractively"]),
 ("He was ______ when he heard the bad news.", "disappointed", ["disappointing", "disappoint", "disappointment"]),
]),
COMM([
 ("Kim: \"Would you like to come to my house for dinner?\" – Hai: \"______\"", "I'd love to. Thank you.", ["Yes, I like.", "No, I don't like dinner.", "Yes, I do."]),
 ("Lan: \"I think teenagers should learn to cook.\" – Ha: \"______ It's a useful life skill.\"", "I couldn't agree more.", ["I don't think so.", "That's not true.", "You're wrong."]),
]),
TEXTC("""Dear Tuan,
How are you? [] I'm sorry I haven't written for so long, but I've been very busy preparing for my exams.
[] We're going to stay in Sa Pa for five days. I'm really looking forward to seeing the rice terraces and trying the local food.
Would you like to come with us? [] My parents say you are very welcome.
[] Write back soon and let me know.
Best wishes,
Long""",
[("I hope you and your family are well.", ["I hope you will never write to me again.", "I'm writing to complain about your behaviour.", "I don't know who you are."]),
 ("Next month, my family is going on a trip to Sa Pa.", ["Last month, my family went to the beach.", "My family never travels anywhere.", "I'm going to stay at home all summer."]),
 ("There's an extra seat in our car.", ["Our car is too small for you.", "We are going by bike.", "You will have to pay a lot of money."]),
 ("I'm sure we'll have a great time together.", ["I'm sure it will be very boring.", "I don't want to go with you.", "I'm afraid I can't go."]),
]),
READ("""Every year on 22 April, more than one billion people in 190 countries celebrate Earth Day. The first Earth Day was held in the USA in 1970, when 20 million Americans went out into the streets to protest against pollution.
On Earth Day, people take part in many different activities. Some plant trees in parks and schools. Others clean up beaches, rivers and streets. Many schools hold competitions in which students make posters or write poems about protecting the environment.
The organisers of Earth Day say that one day is not enough. They want people to change their habits every day, for example by using less plastic, saving water and walking or cycling instead of driving. "Every day should be Earth Day," they say.""",
[("When is Earth Day celebrated?", "On 22 April", ["On 1 January", "In 1970 only", "On the first day of spring"]),
 ("How many people took part in the first Earth Day?", "20 million", ["One billion", "190", "One million"]),
 ("Why did people go into the streets in 1970?", "To protest against pollution", ["To plant trees", "To celebrate a holiday", "To watch a parade"]),
 ("Which activity is NOT mentioned in paragraph 2?", "Turning off lights", ["Planting trees", "Cleaning beaches", "Making posters"]),
 ("What do the organisers mean by \"Every day should be Earth Day\"?", "People should protect the environment every day.", ["There should be a holiday every day.", "People should not work on Earth Day.", "Earth Day should be longer."]),
]),
SYN([
 ("CLOSEST: Many people <u>took part in</u> the clean-up campaign.", "joined", ["watched", "organised", "left"]),
 ("CLOSEST: Using less plastic is a <u>simple</u> way to help the planet.", "easy", ["difficult", "new", "strange"]),
 ("OPPOSITE: People should use <u>less</u> water when they wash the dishes.", "more", ["little", "fewer", "least"]),
]),
TR([
 ("It took me an hour to finish the test.", "I spent an hour finishing the test.", ["I spent an hour to finish the test.", "The test finished me in an hour.", "I finished the test an hour ago."]),
 ("Nobody has used this room for years.", "This room hasn't been used for years.", ["This room has been used for years.", "This room didn't use for years.", "Nobody was used this room for years."]),
 ("\"Are you a new student?\" the teacher asked me.", "The teacher asked me if I was a new student.", ["The teacher asked me was I a new student.", "The teacher asked me if I am a new student.", "The teacher told me I was a new student."]),
 ("I regret not studying harder at school.", "I wish I had studied harder at school.", ["I wish I studied harder at school.", "I wish I didn't study harder at school.", "I'm glad I studied hard at school."]),
]),
CB([
 ("Tom is good at Maths. He is bad at English.", "Tom is good at Maths, but he is bad at English.", ["Tom is good at Maths, so he is bad at English.", "Tom is good at Maths because he is bad at English.", "Tom is good at Maths, or he is bad at English."]),
 ("You don't hurry. You will be late for school.", "Unless you hurry, you will be late for school.", ["Unless you don't hurry, you will be late for school.", "If you hurry, you will be late for school.", "If you didn't hurry, you will be late for school."]),
 ("My grandmother is 80. She still goes jogging every morning.", "Although my grandmother is 80, she still goes jogging every morning.", ["Because my grandmother is 80, she still goes jogging every morning.", "My grandmother is 80, so she still goes jogging.", "Despite my grandmother is 80, she still goes jogging."]),
]),
RO([
 ["Hi, Mum. Can I go to the cinema with my friends tonight?", "Have you finished your homework?", "Yes, I finished it an hour ago.", "OK, but be home before 10 o'clock.", "Thanks, Mum!"],
 ["Kites have been popular in Viet Nam for centuries.", "In the past, children made kites from bamboo and paper.", "Today, kites come in many shapes, such as birds, butterflies and dragons.", "Every year, kite festivals are held in many places, such as Hue and Vung Tau."],
 ["Mr Thanh is a firefighter in our city.", "His job is very dangerous, but he loves it.", "Last year, he saved two children from a burning house.", "Everyone in our neighbourhood respects him."],
 ["To make a good first impression at a job interview, arrive on time.", "Wear neat and suitable clothes.", "During the interview, look at the interviewer and answer questions clearly.", "At the end, don't forget to thank the interviewer."],
]),
]
