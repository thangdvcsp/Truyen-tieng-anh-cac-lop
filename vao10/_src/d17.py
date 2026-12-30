from lib import *
PARTS = [
G([
 ("Every morning, my father ______ the newspaper while he has breakfast.", "reads", ["read", "is reading", "has read"]),
 ("Hurry up! The concert ______ in five minutes.", "is starting", ["started", "has started", "starts at"]),
 ("We ______ each other since we were in kindergarten.", "have known", ["know", "knew", "are knowing"]),
 ("The Olympic Games ______ every four years.", "are held", ["hold", "are holding", "held"]),
 ("If you press this button, the machine ______.", "will stop", ["stopped", "would stop", "had stopped"]),
 ("Lan said she ______ to the cinema the following Sunday.", "would go", ["will go", "goes", "has gone"]),
 ("The doctor ______ treated my grandmother was very kind.", "who", ["whom he", "which", "whose"]),
 ("My mother is busy ______ dinner in the kitchen.", "cooking", ["to cook", "cook", "cooked"]),
 ("You can borrow my bike ______ you bring it back by 6 p.m.", "as long as", ["unless", "although", "so that"]),
 ("Of all the subjects, I find Physics ______.", "the most difficult", ["more difficult", "difficultest", "most difficultly"]),
 ("He's very good ______ fixing computers.", "at", ["in", "on", "for"]),
]),
ERR([
 ("When I {arrived}, everyone {had} {already} {leave}.", 3, "left"),
 ("He {asked} me {where} {did I live}, but I didn't {answer}.", 2, "I lived"),
 ("There {are} a lot of {beautiful} {beach} {in} Viet Nam.", 2, "beaches"),
]),
COMM([
 ("Tuan: \"Let me help you with those bags.\" – Old lady: \"______\"", "Oh, thank you. You're very kind.", ["No, I can't.", "Yes, you're welcome.", "It's my pleasure."]),
 ("Shop assistant: \"How would you like to pay?\" – Customer: \"______\"", "By credit card, please.", ["Fifty dollars.", "Yes, I'd like it.", "No, thank you."]),
]),
SIGN([
 ("Open 24 hours<br>7 days a week", "What does this notice mean?", "The place never closes.", ["The place is open for 24 days.", "The place opens at 7 a.m.", "The place is closed at night."]),
 ("Tickets: Adults 50,000 VND<br>Children (under 12) half price", "How much does a ticket for a 10-year-old cost?", "25,000 VND", ["50,000 VND", "12,000 VND", "100,000 VND"]),
]),
CLOZE("""Chess is one of the oldest board games in the world. It is [] to have started in India about 1,500 years ago. Today, millions of people of all ages play chess. Playing chess has many benefits. First, it helps improve your memory and concentration. Second, it teaches you to plan ahead and think [] you make a move. Some studies have shown that children who play chess often do better [] Maths. In addition, chess can be played anywhere, at any time. You can play with a friend at home or with people from [] the world on the Internet. If you want to keep your brain [], why not learn to play chess?""",
[("believed", ["believing", "belief", "believe"]),
 ("before", ["after", "while", "until"]),
 ("in", ["on", "with", "for"]),
 ("all over", ["over all", "all through", "the whole"]),
 ("active", ["activity", "actively", "act"])]),
READ("""Ten years ago, the Lan family lived in a small flat in the centre of Ho Chi Minh City. Mr Lan worked long hours in an office, and his children spent most of their free time playing computer games. "We were always busy, but we weren't happy," he says.
In 2016, the family made a big decision. They sold their flat and moved to a farm in Lam Dong. At first, life was very hard. They had no experience of farming, and many of their vegetables died. But they didn't give up. They learnt from local farmers and from videos on the Internet.
Today, the family grows organic vegetables and sells them to shops in the city. The children help on the farm after school and have learnt a lot about nature. "We earn less money than before, but we are much healthier and happier," says Mrs Lan.""",
[("Where did the Lan family live ten years ago?", "In a small flat in Ho Chi Minh City", ["On a farm in Lam Dong", "In a big house in Ha Noi", "In a village near the sea"]),
 ("Why did the family decide to move?", "They were busy but not happy.", ["Mr Lan lost his job.", "Their flat was too expensive.", "Their children wanted a farm."]),
 ("What problem did they have at first?", "Many of their vegetables died.", ["They couldn't sell their flat.", "Their children didn't want to go.", "There were no local farmers."]),
 ("How did they learn about farming?", "From local farmers and Internet videos", ["From a university course", "From books only", "From their children"]),
 ("The phrase \"give up\" in paragraph 2 is closest in meaning to ______.", "stop trying", ["move away", "go back", "grow up"]),
 ("Which is TRUE about the family now?", "They earn less money but feel happier.", ["They earn more money than before.", "The children don't help on the farm.", "They want to move back to the city."]),
]),
SYN([
 ("CLOSEST: Chess helps improve your <u>concentration</u>.", "attention", ["memory", "speed", "health"]),
 ("OPPOSITE: At first, life on the farm was very <u>hard</u>.", "easy", ["difficult", "busy", "tiring"]),
]),
TR([
 ("Mai is the most intelligent girl in my class.", "No girl in my class is as intelligent as Mai.", ["Mai is not as intelligent as other girls in my class.", "All the girls in my class are more intelligent than Mai.", "Mai is more intelligent than no girl in my class."]),
 ("I didn't go to the party because I was sick.", "If I hadn't been sick, I would have gone to the party.", ["If I weren't sick, I would go to the party.", "If I had been sick, I would have gone to the party.", "If I hadn't been sick, I wouldn't have gone to the party."]),
 ("\"Don't forget to bring your passport,\" the guide said to us.", "The guide reminded us to bring our passports.", ["The guide reminded us not to bring our passports.", "The guide forgot to bring our passports.", "The guide asked us if we had brought our passports."]),
 ("It's not necessary to book a table in advance.", "You don't need to book a table in advance.", ["You mustn't book a table in advance.", "You have to book a table in advance.", "You can't book a table in advance."]),
]),
CB([
 ("The test was easy. Everyone passed it.", "The test was so easy that everyone passed it.", ["The test was too easy for everyone to pass.", "Although the test was easy, everyone passed it.", "The test was such easy that everyone passed it."]),
 ("He didn't have a map. He got lost.", "Because he didn't have a map, he got lost.", ["Although he didn't have a map, he got lost.", "He didn't have a map, but he got lost.", "Despite not having a map, he got lost."]),
]),
RO([
 ["Hello. Is that Hung?", "Yes, speaking. Who's calling, please?", "It's Thao. Are you free tomorrow afternoon?", "Yes, I think so. Why?", "Would you like to play badminton with me?"],
 ["Our school library has just been repainted.", "It also has new tables, chairs and computers.", "Students can now borrow e-books as well as paper books.", "Since the changes, more students have visited the library every day."],
 ["Last year, I joined my school's football team.", "At first, I wasn't very good, and I often missed the ball.", "My coach told me to practise every day.", "After a few months, I became one of the best players in the team."],
]),
]
