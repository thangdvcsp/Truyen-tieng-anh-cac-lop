from lib import *
PARTS = [
G([
 ("Mr Hai ______ English at our school for fifteen years.", "has taught", ["teaches", "taught", "is teaching"]),
 ("The plane ______ off at 7 a.m. tomorrow, so don't be late.", "takes", ["took", "has taken", "was taking"]),
 ("I ______ along the street when I saw an accident.", "was walking", ["walked", "am walking", "have walked"]),
 ("The old bridge ______ at the moment, so we have to use the ferry.", "is being repaired", ["is repairing", "repairs", "has repaired"]),
 ("If I had known about the test, I ______ for it.", "would have prepared", ["would prepare", "will prepare", "prepared"]),
 ("The guide told us ______ close to the group.", "to stay", ["stay", "staying", "stayed"]),
 ("The village ______ I was born is now a busy town.", "in which", ["which", "that", "whom"]),
 ("Thu suggested ______ a picnic by the lake.", "having", ["to have", "have", "had"]),
 ("______ he was very busy, he still found time to help me.", "Even though", ["Despite", "Because", "As a result"]),
 ("The more money he earns, ______ he spends.", "the more", ["more", "the most", "the much"]),
 ("She is very proud ______ her son's success.", "of", ["on", "at", "with"]),
 ("I don't know how to ______ this problem.", "deal with", ["take after", "go over", "turn into"]),
]),
WF([
 ("The ______ caused by the earthquake was very serious.", "damage", ["damaging", "damaged", "damages to"]),
 ("We must protect ______ animals from hunters.", "endangered", ["danger", "dangerous", "dangerously"]),
]),
COMM([
 ("Vy: \"Excuse me, how can I get to the train station?\" – Policeman: \"______\"", "Take the number 9 bus.", ["It's very old.", "It opens at 6 a.m.", "Yes, you can."]),
 ("Dung: \"Do you think it will rain this afternoon?\" – Lan: \"______\"", "I hope not. I want to go cycling.", ["Yes, I do rain.", "No, it isn't.", "It rained yesterday."]),
]),
CLOZE("""Have you ever heard of "fast fashion"? It is a term used to describe cheap clothes that are made quickly to follow the latest trends. Thanks to fast fashion, people can buy new clothes more [] than ever before. However, it has serious effects [] the environment. Making clothes uses a lot of water and energy, and many cheap clothes are thrown away after being worn only a few times. Experts suggest that we should buy fewer clothes of better quality. We can also give our old clothes to charity or [] them into something new. [] doing these things, we can help reduce waste. Remember: the most sustainable clothes are the ones you [] have.""",
[("often", ["oftenly", "usual", "ever"]),
 ("on", ["in", "for", "to"]),
 ("turn", ["take", "make", "bring"]),
 ("By", ["With", "In", "For"]),
 ("already", ["yet", "still not", "ever"])]),
READ("""Viet Nam has more than 3,000 kilometres of coastline and many beautiful beaches. Every summer, millions of tourists come to the beaches in Nha Trang, Da Nang and Phu Quoc. Tourism brings a lot of money and jobs to local people.
However, tourism also causes problems. Many tourists leave rubbish on the beaches, and hotels pour dirty water into the sea. In some places, coral reefs have been damaged by boats and divers. Local people say that the sea is not as clean as it used to be.
To protect the beaches, some cities have started new rules. In Da Nang, people who leave rubbish on the beach can be fined. Some hotels have also stopped using plastic straws and bottles. Tourists can help too: they should take their rubbish home and never touch or break the coral.""",
[("What does tourism bring to local people?", "Money and jobs", ["Dirty water", "Coral reefs", "Plastic bottles"]),
 ("According to paragraph 2, coral reefs have been damaged by ______.", "boats and divers", ["fishermen", "local people", "hotels"]),
 ("The phrase \"used to be\" in paragraph 2 suggests that the sea ______.", "was cleaner in the past", ["is cleaner now", "has never been clean", "will be clean in the future"]),
 ("What happens in Da Nang to people who leave rubbish on the beach?", "They may have to pay a fine.", ["They must leave the city.", "They have to clean hotels.", "They can't swim any more."]),
 ("Which of the following is TRUE?", "Some hotels have stopped using plastic straws.", ["Tourists are allowed to break coral.", "Viet Nam has 300 kilometres of coastline.", "Tourism causes no problems."]),
 ("What is the best title for the passage?", "Tourism and Our Beaches", ["How to Become a Diver", "The Best Hotels in Da Nang", "Fishing in Viet Nam"]),
]),
ERR([
 ("My father {has} {bought} a new car {two weeks} {ago}.", 0, "bought (bỏ has)"),
 ("Lan {prefers} {reading} books {than} {watching} TV.", 2, "to"),
]),
SYN([
 ("CLOSEST: Tourism brings a lot of money to <u>local</u> people.", "living in the area", ["foreign", "rich", "young"]),
 ("OPPOSITE: Many cheap clothes are <u>thrown away</u> after a few times.", "kept", ["sold", "washed", "worn out"]),
]),
TR([
 ("Let's turn off the lights to save energy.", "Why don't we turn off the lights to save energy?", ["Why didn't we turn off the lights?", "We turned off the lights but didn't save energy.", "The lights turned off to save energy."]),
 ("He started playing the guitar when he was ten.", "He has played the guitar since he was ten.", ["He has played the guitar for he was ten.", "He played the guitar for ten years.", "He hasn't played the guitar since he was ten."]),
 ("\"I'm sorry I broke your glasses,\" Nam said to me.", "Nam apologised for breaking my glasses.", ["Nam apologised me to break my glasses.", "Nam thanked me for breaking his glasses.", "Nam denied breaking my glasses."]),
 ("You must not take photos in the museum.", "Taking photos in the museum is not allowed.", ["Taking photos in the museum is allowed.", "You don't have to take photos in the museum.", "You needn't take photos in the museum."]),
 ("My house is smaller than Lan's house.", "Lan's house is bigger than mine.", ["Lan's house is smaller than mine.", "My house is as big as Lan's house.", "My house is bigger than Lan's house."]),
]),
RO([
 ["Hi, Huy. Did you enjoy your trip to Da Lat?", "Yes, I did. The weather was cool and fresh.", "What did you do there?", "I visited the flower gardens and Xuan Huong Lake.", "It sounds wonderful. I'd love to go there one day."],
 ["Getting enough sleep is important for teenagers.", "Doctors say they need between eight and ten hours of sleep a night.", "However, many teenagers stay up late to play games or chat online.", "As a result, they feel sleepy and can't concentrate at school."],
 ["The water puppet show started about 1,000 years ago in the Red River Delta.", "In the past, farmers performed it in ponds after the rice harvest.", "The puppets are made of wood and controlled by long poles under the water.", "Today, it has become a popular show for tourists in Ha Noi."],
 ["Dear Sir or Madam,", "I am interested in joining your volunteer programme in Ha Giang this summer.", "I enjoy working with children and I can teach basic English.", "Could you please send me more information about the programme?", "Yours faithfully, Vu Thanh"],
]),
]
