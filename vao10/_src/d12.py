from lib import *
PARTS = [
G([
 ("How often ______ your grandparents?", "do you visit", ["you visit", "are you visiting", "did you visited"]),
 ("We ______ dinner when the earthquake happened.", "were having", ["had", "have had", "are having"]),
 ("I ______ to Phu Quoc before, so this is my first time.", "have never been", ["never went", "had been", "was never"]),
 ("The results of the exam ______ next week.", "will be announced", ["will announce", "announce", "are announcing"]),
 ("Unless you ______ your passport, you can't travel abroad.", "have", ["don't have", "will have", "had"]),
 ("Mai asked her mother if she ______ go to the party.", "could", ["can", "may not", "does"]),
 ("Ha Long Bay, ______ was recognised by UNESCO, attracts millions of tourists.", "which", ["that", "who", "where"]),
 ("They stopped ______ a rest because they were very tired.", "to have", ["having", "have", "had"]),
 ("Of the two shirts, I like the ______ one.", "cheaper", ["cheapest", "most cheap", "cheap"]),
 ("Could you turn ______ the radio? I can't hear it.", "up", ["off", "down", "away"]),
 ("Nobody phoned me while I was out, ______?", "did they", ["didn't they", "did he", "was it"]),
]),
ERR([
 ("If I {am} you, I {would} {take} the job {offer}.", 0, "were"),
 ("My parents {let} me {to stay} up late {at} {weekends}.", 1, "stay"),
 ("She {was} {so} a kind girl {that} everyone {liked} her.", 1, "such"),
 ("We {haven't} {seen} each other {since} {two years}.", 2, "for"),
]),
SIGN([
 ("BUS 21<br>Every 15 minutes · 6 a.m. – 9 p.m.", "Which is TRUE?", "You can catch bus 21 four times an hour.", ["Bus 21 runs all night.", "Bus 21 comes once a day.", "The bus journey takes 15 minutes."]),
 ("STAFF ONLY", "What does this sign mean?", "Only people who work here can go in.", ["Everyone is welcome.", "Staff can't go in.", "The shop is closed."]),
]),
CLOZE("""Have you ever visited a craft village? Viet Nam has more than 2,000 craft villages, and many of them are hundreds of years old. Each village is famous [] a particular product. For example, Van Phuc is known for silk, Dong Ho for folk paintings and Bat Trang for pottery. The skills are [] down from generation to generation. Today, many craft villages have become popular [] destinations. Visitors can watch artisans at work and even try making things [] . However, some villages are facing difficulties because young people are not interested [] learning traditional crafts. Instead, they move to cities to look for better-paid jobs.""",
[("for", ["of", "with", "about"]),
 ("passed", ["handed in", "turned", "put"]),
 ("tourist", ["tour", "tourism of", "touring"]),
 ("themselves", ["itself", "himself", "ourselves"]),
 ("in", ["on", "at", "with"])]),
READ("""Many people think that sharks are dangerous animals that often attack humans. In fact, sharks kill fewer than ten people a year around the world. You are more likely to be hit by lightning than attacked by a shark.
On the other hand, humans kill about 100 million sharks every year. Many are caught for their fins, which are used to make soup. Others are caught by accident in fishing nets. Because sharks grow slowly and have few babies, their numbers are falling quickly. Some kinds of sharks may soon become extinct.
This is a serious problem because sharks are important for the ocean. As top hunters, they keep the number of other fish in balance. Without sharks, the whole ocean ecosystem could be damaged.""",
[("According to the passage, how many people do sharks kill each year?", "Fewer than ten", ["About 100", "About 100 million", "Thousands"]),
 ("What does the writer compare shark attacks with?", "Being hit by lightning", ["Being bitten by a dog", "Having a car accident", "Getting lost at sea"]),
 ("Why are shark numbers falling quickly?", "They grow slowly and have few babies.", ["They eat too many fish.", "The ocean is getting colder.", "They kill each other."]),
 ("The word \"extinct\" in paragraph 2 means ______.", "no longer existing", ["very dangerous", "very large", "very popular"]),
 ("Why are sharks important for the ocean?", "They keep the number of other fish in balance.", ["They clean the water.", "They make soup for other fish.", "They protect fishermen."]),
 ("What is the writer's main purpose?", "To show that sharks need protecting", ["To warn people not to swim in the sea", "To explain how to make shark fin soup", "To describe different kinds of fish"]),
]),
SYN([
 ("CLOSEST: The football match was <u>put off</u> because of the rain.", "delayed", ["started", "won", "watched"]),
 ("CLOSEST: Our teacher <u>explained</u> the lesson clearly.", "made clear", ["forgot", "finished", "wrote"]),
 ("OPPOSITE: Some kinds of sharks are now <u>rare</u>.", "common", ["unusual", "dangerous", "small"]),
]),
CB([
 ("I didn't know you were in hospital. I didn't visit you.", "If I had known you were in hospital, I would have visited you.", ["If I knew you were in hospital, I would visit you.", "If I had known you were in hospital, I wouldn't have visited you.", "Unless I knew you were in hospital, I would visit you."]),
 ("The car is very expensive. I can't buy it.", "The car is too expensive for me to buy.", ["The car is expensive enough for me to buy.", "The car is so expensive that I can buy it.", "The car is very expensive, so I can buy it."]),
]),
TR([
 ("Shall I help you with the washing-up?", "Would you like me to help you with the washing-up?", ["Would you like to help me with the washing-up?", "Do you help me with the washing-up?", "Can you do the washing-up for me?"]),
 ("We last went camping three years ago.", "We haven't gone camping for three years.", ["We have gone camping for three years.", "We went camping for three years.", "We haven't gone camping three years ago."]),
 ("\"Have you finished the report?\" the manager asked Hung.", "The manager asked Hung if he had finished the report.", ["The manager asked Hung had he finished the report.", "The manager asked Hung if he has finished the report.", "The manager told Hung to finish the report."]),
]),
RO([
 ["What are you going to do after you leave school?", "I'd like to become a tour guide.", "Really? Why?", "Because I love travelling and meeting new people.", "That sounds like a perfect job for you."],
 ["The Internet has changed the way we shop.", "Now we can buy almost anything online with just a few clicks.", "The goods are delivered to our homes in a few days.", "However, we should be careful because some online shops sell fake products."],
 ["Dear Mr Binh,", "I saw your advertisement for a summer job at your café.", "I am sixteen and I have worked as a waiter before.", "I am available from June to August.", "Yours sincerely, Do Hai"],
 ["My hometown is a small town by the sea.", "It used to be a quiet fishing village.", "Now it has many hotels and restaurants for tourists.", "Although it is busier, I still love it very much."],
]),
]
