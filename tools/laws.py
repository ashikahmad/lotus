# Content for every card. Edit here, then run:  python3 tools/build.py
CATEGORIES = {
    "time":   {"name": "Time & Work",      "color": "#B5531F"},
    "think":  {"name": "Thinking",         "color": "#2F5D8C"},
    "people": {"name": "People",           "color": "#6B3F99"},
    "luck":   {"name": "Luck & Leverage",  "color": "#1F7560"},
}

LAWS = [
    {
        "n": 1, "slug": "murphys-law", "original": 'Coined at Edwards Air Force Base during the U.S. Air Force MX981 project, 1949.', "cat": "luck", "name": "Murphy’s Law",
        "law": "Anything that can go wrong will go wrong.",
        "card_law": "Anything that can go wrong will go wrong.",
        "short": "Plan for setbacks and keep a backup ready.",
        "explain": [
            "Murphy’s Law isn’t pessimism; it’s a design principle. If a part can be fitted backwards, someone eventually will fit it backwards. If a plan depends on everything going right, it will fail the first time something doesn’t.",
            "The useful response is not to worry more but to build in margins: checklists, spare time, a second copy, a way to undo.",
        ],
        "history": [
            "The law is usually traced to 1949 and the U.S. Air Force’s rocket-sled experiments at Edwards Air Force Base (project MX981), which tested how much deceleration a human body could survive. Engineer Edward A. Murphy Jr. found that a set of sensors had been wired in a way that made every reading useless, and remarked on how anything that could be done wrong would be.",
            "The project’s flight surgeon, Dr. John Paul Stapp, repeated the idea at a press conference, and “Murphy’s Law” spread through aerospace engineering and then into everyday speech. Similar sayings existed earlier, so Murphy named it more than invented it.",
        ],
        "use": ["Before a launch, trip or presentation, ask “what’s the single thing most likely to break?”", "Make important steps impossible to do the wrong way, rather than relying on people being careful."],
        "sources": [
            ("Murphy’s law — Wikipedia", "https://en.wikipedia.org/wiki/Murphy%27s_law"),
        ],
    },
    {
        "n": 2, "slug": "parkinsons-law", "original": 'C. Northcote Parkinson, “Parkinson’s Law,” The Economist, 19 November 1955; book Parkinson’s Law (1957).', "cat": "time", "name": "Parkinson’s Law",
        "law": "Work expands so as to fill the time available for its completion.",
        "card_law": "Work expands to fill the time available for its completion.",
        "short": "Set tight deadlines so tasks don’t drag on.",
        "explain": [
            "Give a task a week and it takes a week; give it a day and it often takes a day. Extra time rarely becomes free time. It turns into extra polishing, extra meetings, and extra worrying.",
            "Shorter, honest deadlines force you to decide what actually matters and skip the rest.",
        ],
        "history": [
            "British naval historian C. Northcote Parkinson opened a satirical essay in The Economist in November 1955 with this line. He illustrated it with the British Colonial Office, whose staff kept growing even as the empire it administered was shrinking.",
            "He expanded the essay into the 1957 book Parkinson’s Law, and the first sentence took on a life of its own as a rule about personal productivity.",
        ],
        "use": ["Break big projects into short, fixed time boxes.", "When a task has no deadline, give it one, and make it slightly uncomfortable."],
        "sources": [
            ("Parkinson’s law — Wikipedia", "https://en.wikipedia.org/wiki/Parkinson%27s_law"),
        ],
    },
    {
        "n": 3, "slug": "hofstadters-law", "original": 'Douglas R. Hofstadter, Gödel, Escher, Bach: an Eternal Golden Braid (1979).', "cat": "time", "name": "Hofstadter’s Law",
        "law": "It always takes longer than you expect, even when you take into account Hofstadter’s Law.",
        "card_law": "It always takes longer than you expect, even when you take Hofstadter’s Law into account.",
        "short": "Add a generous buffer to every estimate.",
        "explain": [
            "We imagine the version of a task where nothing interrupts us. Real work includes surprises we can’t list in advance, so our estimates come out short.",
            "The joke is that knowing this doesn’t cure it: even padded estimates tend to slip. The fix is to measure how long things actually took last time and plan from that.",
        ],
        "history": [
            "Cognitive scientist Douglas Hofstadter coined the law in his 1979 book Gödel, Escher, Bach: an Eternal Golden Braid, while discussing how long it was taking computers to beat strong human chess players.",
            "Its self-referential twist suits the book, which is about loops, recursion and systems that refer to themselves. Programmers and project managers adopted it as a rueful motto.",
        ],
        "use": ["Base estimates on how long similar work really took, not on how long it ‘should’ take.", "Keep a visible buffer in schedules instead of hiding it inside each task."],
        "sources": [
            ("Hofstadter’s law — Wikipedia", "https://en.wikipedia.org/wiki/Hofstadter%27s_law"),
        ],
    },
    {
        "n": 4, "slug": "hanlons-razor", "original": 'Robert J. Hanlon, in Arthur Bloch, Murphy’s Law Book Two (1980).', "cat": "think", "name": "Hanlon’s Razor",
        "law": "Never attribute to malice that which is adequately explained by stupidity.",
        "card_law": "Never attribute to malice what is adequately explained by stupidity.",
        "short": "Most mistakes are careless, not personal attacks.",
        "explain": [
            "When someone forgets to reply, breaks something, or gets in your way, the likeliest explanation is that they were busy, distracted or didn’t know, not that they’re out to get you.",
            "Assuming carelessness first keeps you calm, protects relationships, and usually turns out to be correct. It is a starting assumption, not a promise that nobody ever acts in bad faith.",
        ],
        "history": [
            "The phrasing was submitted by Robert J. Hanlon to Arthur Bloch’s 1980 humor collection Murphy’s Law Book Two, which is why it carries his name.",
            "The idea is much older. Writers including Goethe, in The Sorrows of Young Werther (1774), observed that misunderstanding and neglect cause more trouble in the world than deliberate wickedness. Like Occam’s Razor, it is called a “razor” because it helps shave away unlikely explanations.",
        ],
        "use": ["Before replying to something that annoyed you, write down the most innocent explanation.", "Ask a clarifying question before assuming intent."],
        "sources": [
            ("Hanlon’s razor — Wikipedia", "https://en.wikipedia.org/wiki/Hanlon%27s_razor"),
        ],
    },
    {
        "n": 5, "slug": "pareto-principle", "original": 'Vilfredo Pareto, Cours d’économie politique (1896–97); named by Joseph M. Juran.', "cat": "luck", "name": "The Pareto Principle",
        "law": "Roughly 80% of effects come from 20% of causes.",
        "card_law": "Roughly 80% of effects come from 20% of causes.",
        "short": "Find the vital 20% and focus your effort there.",
        "explain": [
            "Results are rarely spread evenly. A few customers bring most of the revenue, a few bugs cause most of the crashes, a few habits drive most of your progress.",
            "The exact numbers vary, and 80/20 is a rule of thumb rather than a law of nature. The point is to look for the small set of inputs that matter most and give them your best attention.",
        ],
        "history": [
            "Italian economist Vilfredo Pareto noted in the 1890s that about 80% of the land in Italy was owned by about 20% of the people, and found similarly lopsided patterns in other countries.",
            "Decades later, management consultant Joseph M. Juran generalized the idea to quality control, calling it the rule of “the vital few and the trivial many,” and named it after Pareto.",
        ],
        "use": ["List your tasks and mark the few that drive most of the outcome; do those first.", "When fixing problems, sort them by impact and start at the top."],
        "sources": [
            ("Pareto principle — Wikipedia", "https://en.wikipedia.org/wiki/Pareto_principle"),
        ],
    },
    {
        "n": 6, "slug": "hicks-law", "original": 'W. E. Hick, “On the rate of gain of information,” Quarterly Journal of Experimental Psychology (1952); R. Hyman (1953).', "cat": "think", "name": "Hick’s Law",
        "law": "The time it takes to make a decision increases with the number of choices.",
        "card_law": "The time it takes to decide increases with the number of choices.",
        "short": "Cut options down to make decisions faster.",
        "explain": [
            "Every extra option is one more thing to compare. A menu with 80 dishes takes longer to order from than one with eight, and people often leave feeling less sure of their choice.",
            "The growth isn’t one-for-one: doubling the options adds a roughly fixed amount of extra time. But it adds up, especially for small, frequent decisions.",
        ],
        "history": [
            "British psychologist William Edmund Hick (1952) and American psychologist Ray Hyman (1953) ran experiments in which people pressed a button matching one of several lights. Reaction time rose with the logarithm of the number of choices.",
            "The finding, also called the Hick–Hyman law, became a cornerstone of interface design, where it argues for fewer menu items and clearer defaults.",
        ],
        "use": ["Narrow choices to a shortlist of three before deciding.", "Set sensible defaults so most decisions don’t need to be made at all."],
        "sources": [
            ("Hick’s law — Wikipedia", "https://en.wikipedia.org/wiki/Hick%27s_law"),
        ],
    },
    {
        "n": 7, "slug": "peter-principle", "original": 'Laurence J. Peter and Raymond Hull, The Peter Principle (1969).', "cat": "people", "name": "The Peter Principle",
        "law": "In a hierarchy, every employee tends to rise to their level of incompetence.",
        "card_law": "In a hierarchy, every employee tends to rise to their level of incompetence.",
        "short": "Being great at one job doesn’t mean being great at the next.",
        "explain": [
            "People are promoted for doing their current job well. But the next job often needs different skills: the best engineer may not be the best manager. Promotions stop when someone lands in a role they can’t do well, so over time many roles end up filled by people who are struggling.",
            "The cure is to promote based on the skills the new role requires, and to make it normal to step back or move sideways.",
        ],
        "history": [
            "Canadian educator Laurence J. Peter and writer Raymond Hull set out the principle in their 1969 book The Peter Principle, a satire of organizational life written in a deadpan, pseudo-scientific style.",
            "Despite the humor, later research has found evidence for the effect, for example in studies of sales staff promoted into management.",
        ],
        "use": ["When promoting, test for the new role’s skills, not just success in the old one.", "Offer growth paths that don’t require becoming a manager."],
        "sources": [
            ("Peter principle — Wikipedia", "https://en.wikipedia.org/wiki/Peter_principle"),
        ],
    },
    {
        "n": 8, "slug": "dunning-kruger-effect", "original": 'Justin Kruger and David Dunning, “Unskilled and Unaware of It,” Journal of Personality and Social Psychology 77(6), 1999.', "cat": "people", "name": "Dunning-Kruger Effect",
        "law": "People with low ability in a task tend to overestimate their competence.",
        "card_law": "People with low ability tend to overestimate their competence.",
        "short": "The more you learn, the more you realize you don’t know.",
        "explain": [
            "The skills you need to do something well are often the same skills you need to notice you’re doing it badly. Beginners can’t see their own mistakes, so they feel more confident than they should.",
            "As you learn, you start spotting what you don’t know, and confidence often dips before it recovers. Experts, meanwhile, sometimes underrate themselves because they assume others find things as easy as they do.",
        ],
        "history": [
            "Social psychologists David Dunning and Justin Kruger described the effect in a 1999 paper, “Unskilled and Unaware of It,” in the Journal of Personality and Social Psychology. Students who scored lowest on tests of logic, grammar and humor greatly overestimated how well they had done.",
            "The popular “Mount Stupid” curve is an internet illustration, not a chart from the paper, and some researchers argue part of the effect is a statistical artifact. The core finding, that self-assessment is weakest where skill is weakest, has held up in many studies.",
        ],
        "use": ["When you feel very sure about something new to you, look for an expert to check your work.", "Ask for specific feedback; it’s the fastest way to see your blind spots."],
        "sources": [
            ("Dunning–Kruger effect — Wikipedia", "https://en.wikipedia.org/wiki/Dunning%E2%80%93Kruger_effect"),
        ],
    },
    {
        "n": 9, "slug": "goodharts-law", "original": 'Charles Goodhart, “Problems of Monetary Management: the U.K. Experience” (1975); phrasing by Marilyn Strathern (1997).', "cat": "people", "name": "Goodhart’s Law",
        "law": "When a measure becomes a target, it ceases to be a good measure.",
        "card_law": "When a measure becomes a target, it ceases to be a good measure.",
        "short": "People game the number instead of improving the real thing.",
        "explain": [
            "A number is useful because it tracks something you care about. Once people are rewarded for the number itself, they find ways to move it without improving the real thing: call centers rush calls to hit time targets, and schools teach to the test.",
            "Use several measures together, keep asking what each one is for, and watch for results that look too good.",
        ],
        "history": [
            "British economist Charles Goodhart made the point in a 1975 paper on monetary policy, noting that a statistical pattern tends to break down once the government starts relying on it for control.",
            "The short, widely quoted version comes from anthropologist Marilyn Strathern, who restated it in 1997 while writing about audits in British universities.",
        ],
        "use": ["Pair every target with a check on the quality behind it.", "Rotate or review metrics when people start optimizing for them."],
        "sources": [
            ("Goodhart’s law — Wikipedia", "https://en.wikipedia.org/wiki/Goodhart%27s_law"),
        ],
    },
    {
        "n": 10, "slug": "occams-razor", "original": 'William of Ockham, 14th century; Latin wording from John Punch’s 1639 commentary.', "cat": "think", "name": "Occam’s Razor",
        "law": "Entities should not be multiplied beyond necessity.",
        "card_law": "Entities should not be multiplied beyond necessity.",
        "short": "Prefer the simplest explanation that fits the facts.",
        "explain": [
            "When two explanations fit the evidence equally well, the one with fewer assumptions is usually the better bet. Each extra assumption is another thing that could be wrong.",
            "It’s a guide, not a proof. Sometimes the truth is complicated, but you should need evidence before you add complications.",
        ],
        "history": [
            "The principle is named after William of Ockham (c. 1287–1347), an English Franciscan friar and philosopher who argued repeatedly that plurality should not be posited without necessity.",
            "The famous Latin wording, often translated as above, was written later, in a 1639 commentary by the Irish theologian John Punch. The term “razor” refers to shaving away unnecessary assumptions.",
        ],
        "use": ["When debugging or diagnosing, check the simple, common causes first.", "Be suspicious of explanations that need many things to be true at once."],
        "sources": [
            ("Occam’s razor — Wikipedia", "https://en.wikipedia.org/wiki/Occam%27s_razor"),
        ],
    },
    {
        "n": 11, "slug": "chestertons-fence", "original": 'G. K. Chesterton, The Thing (1929), chapter “The Drift from Domesticity.”', "cat": "think", "name": "Chesterton’s Fence",
        "law": "Don’t remove a fence until you know why it was put up.",
        "card_law": "Don’t remove a fence until you know why it was put up.",
        "short": "Rules often have reasons you can’t see yet.",
        "explain": [
            "A rule, process or line of code that looks pointless was probably added by someone for a reason. That reason may be outdated, but you can only know once you’ve found it.",
            "This isn’t an argument against change. It’s a request to do the homework first, so you don’t reintroduce the problem the fence was solving.",
        ],
        "history": [
            "English writer G. K. Chesterton described the parable in his 1929 book The Thing. A reformer comes across a fence across a road and wants it cleared away because he can’t see its use. A wiser reformer tells him to go and find out why it was built, and only then come back to discuss removing it.",
            "The parable became popular in engineering, policy and management circles under the name “Chesterton’s Fence.”",
        ],
        "use": ["Before deleting a rule or process, ask who added it and why.", "Check old notes, history or commit logs before ‘cleaning up’ something you didn’t build."],
        "sources": [
            ("G. K. Chesterton (Chesterton’s fence) — Wikipedia", "https://en.wikipedia.org/wiki/G._K._Chesterton#Chesterton's_fence"),
        ],
    },
    {
        "n": 12, "slug": "brooks-law", "original": 'Frederick P. Brooks Jr., The Mythical Man-Month (1975).', "cat": "time", "name": "Brooks’s Law",
        "law": "Adding manpower to a late software project makes it later.",
        "card_law": "Adding manpower to a late software project makes it later.",
        "short": "New people need onboarding, and coordination grows with team size.",
        "explain": [
            "New people need time to learn the project, and the experts must stop working to teach them. Every added person also adds conversations to keep in sync: five people have ten pairs to coordinate, ten people have forty-five.",
            "Some work simply can’t be split. As Brooks noted, bearing a child takes nine months no matter how many women are assigned.",
        ],
        "history": [
            "Fred Brooks, who managed IBM’s huge OS/360 operating-system project in the 1960s, stated the law in his 1975 book The Mythical Man-Month.",
            "Brooks himself called it an “outrageous oversimplification”; adding people early, or to work that can be cleanly divided, can help. But the core warning has stayed a classic of software management.",
        ],
        "use": ["If a project is late, cut scope or move the date before adding people.", "Add people early, and give them well-separated pieces of work."],
        "sources": [
            ("Brooks’s law — Wikipedia", "https://en.wikipedia.org/wiki/Brooks%27s_law"),
        ],
    },
    {
        "n": 13, "slug": "kidlins-law", "original": 'Origin unknown.', "cat": "think", "name": "Kidlin’s Law",
        "law": "If you write the problem down clearly, then the matter is half solved.",
        "card_law": "If you write a problem down clearly, the matter is half solved.",
        "short": "Put a messy problem into words before you try to fix it.",
        "explain": [
            "A worry in your head feels huge and vague. Writing it down forces you to say exactly what is wrong, what you’ve tried, and what “solved” would look like, and that often reveals the next step.",
            "It’s the same reason explaining a bug to a colleague so often fixes it before they say a word.",
        ],
        "history": [
            "Despite the name, nobody has found a real person called Kidlin behind it. The saying circulates widely in productivity writing, and its origin is unknown.",
            "Whatever its source, the idea echoes a long tradition, from scientists’ notebooks to the advice that a problem well stated is half solved.",
        ],
        "use": ["When stuck, write one sentence: “The problem is…”, then a second: “I’ll know it’s solved when…”", "Write the question out in full before asking someone for help."],
        "sources": [
            ("Kidlin’s Law: the shortcut to clarity — Sahil Bloom", "https://www.sahilbloom.com/newsletter/kidlins-law-the-shortcut-to-clarity"),
        ],
    },
    {
        "n": 14, "slug": "falklands-law", "original": 'Lucius Cary, 2nd Viscount Falkland, speech in the House of Commons, 1641.', "cat": "time", "name": "Falkland’s Law",
        "law": "Where it is not necessary to change, it is necessary not to change.",
        "card_law": "When it is not necessary to make a decision, it is necessary not to decide.",
        "short": "If you can afford to wait for more information, wait.",
        "explain": [
            "Deciding early can feel decisive, but it locks you in before you know as much as you will later. If nothing forces your hand, waiting keeps options open and lets new information arrive.",
            "The skill is telling the difference between a decision that truly can wait and procrastination that only feels like patience.",
        ],
        "history": [
            "The line comes from Lucius Cary, 2nd Viscount Falkland, in a 1641 speech in the English House of Commons. He was arguing against abolishing bishops outright, saying existing checks on their power were enough.",
            "Modern “laws of life” lists usually rephrase it as advice about decisions, as on this card. Falkland himself was talking about political change.",
        ],
        "use": ["Ask “what’s the latest responsible moment to decide this?”", "Gather one more key piece of information if the delay costs little."],
        "sources": [
            ("Lucius Cary, 2nd Viscount Falkland — Wikipedia", "https://en.wikipedia.org/wiki/Lucius_Cary,_2nd_Viscount_Falkland"),
        ],
    },
    {
        "n": 15, "slug": "segals-law", "original": 'American newspapers, 1930; later credited to Lee Segall (1961) and printed as “Segal’s Law” by Arthur Bloch.', "cat": "think", "name": "Segal’s Law",
        "law": "A man with a watch knows what time it is. A man with two watches is never sure.",
        "card_law": "A man with a watch knows the time. A man with two watches is never sure.",
        "short": "Too many sources breed doubt; pick one you trust.",
        "explain": [
            "With one source you act; with two that disagree, you hesitate. Conflicting dashboards, advisors or news feeds can leave you less certain than having just one.",
            "The deeper lesson cuts both ways: a single watch could be wrong too. Choose a trusted source of truth, and check it against a standard now and then rather than constantly.",
        ],
        "history": [
            "The joke appeared in American newspapers by 1930. In 1961 a newspaper column credited it to Lee Segall of the Dallas radio station KIXL, though he was repeating a long-circulating saying.",
            "Arthur Bloch’s Murphy’s Law books later printed it as “Segal’s Law,” misspelling the name, and that label stuck.",
        ],
        "use": ["Agree on one source of truth for key numbers in a team.", "When sources conflict, find out why instead of averaging them."],
        "sources": [
            ("Segal’s law — Wikipedia", "https://en.wikipedia.org/wiki/Segal%27s_law"),
            ("Quote origin: a person with one watch… — Quote Investigator", "https://quoteinvestigator.com/2022/07/04/watch/"),
        ],
    },
]
