# Rat King's Hideaway (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rat_King's_Hideaway)

encounter = {
    "name": "Rat King's Hideaway",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rat_King's_Hideaway",
    "description": "Of all the tiny tunnels you've seen while wandering through here, this one strangely has a blue carpet feeding into it. Looks like a rat is going through it too, and its got something on it's tail..",
    "choices": [
        {
            "text": "Leave it alone.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Slowly crawl through the tiny tunnel.",
            "outcome": "You begin crawling through, following the rat that almost seems to be leading you somewhere.. After what felt like an eternity, you reach the end of the tunnel, and are greeted with some sort of hideaway. There are large rats standing on.. two legs?! They're equipped with shields and spears.",
            "choices": [
                {
                    "text": "...",
                    "outcome": "At the end of the carpet, you can see a smaller, more normal rat wearing a crown and a blue cloak. It seems like he's the leader. His eyes, glow a piercing blue, emanating some sort of electricity from them.",
                    "choices": [
                        {
                            "text": "Uhh, Hello?",
                            "outcome": "\"Who are you, state your purpose in coming here. Be concise, otherwise I'll have you thrown out of here.\" The rat stares deep into your soul, sounds like his voice is echoing through your mind. Any will to fight back as it is starting to wane.",
                            "choices": [
                                {
                                    "text": "Fight",
                                    "outcome": "\"Ha.. HAHA.. HAHAHAHA!\" The king laughs, and the rest of the rats in the room begin to laugh as well. \"You want to pick a fight with.. US? Truly? In this room alone there are over 12 guards. Do you see those tunnels on the walls? At my beck and call I can bring more soldiers than you can count to my aide. I'll give you a chance to change your mind.\"",
                                    "choices": [
                                        {
                                            "text": "Wait, we've change our mind and deeply apologize. We thought you were hostile.",
                                            "outcome": "\"It seems you've come to your senses.. now that you realize how futile your efforts would've been. Very well, I'll ignore this transgression just once.\" Perhaps if you were truly fearless, initiating a battle like this would be possible..(Continues dialogue)",
                                            "choices": [],
                                        },
                                    ],
                                },
                                {
                                    "text": "We want to know more about whats going on in these tunnels.",
                                    "outcome": "\"Interesting. To believe you've come all the way to my throne room to ask about something like this. GUARDS! Summon my champion. He'll inform you of the knowledge you seek.\"",
                                    "choices": [
                                        {
                                            "text": "Understood.",
                                            "outcome": "Through the door to the right of the king, emerges a man. He bears the same spear and shield as the others, but notably wears a blue scarf. His eyes resemble that of the king, unlike the others. \"Hey there! Come on in the back room, I’ll fill you in there. I'll also prepare a meal for you as well.\"",
                                            "choices": [
                                                {
                                                    "text": "Follow him.",
                                                    "outcome": "\"So! What is it you wanted to know?\"",
                                                    "choices": [
                                                        {
                                                            "text": "Never mind, im not particularly interested, thanks for the cheese though.",
                                                            "outcome": "Encounter ends",
                                                            "choices": [],
                                                        },
                                                        {
                                                            "text": "How are you able to talk to me, and why do you guys have humanoid bodies?",
                                                            "outcome": "\"Ah, I guess this is unnatural to you. There is a scientist who roams these sewers, experimenting on us rats. I don't know what his end goal is, but he's been down here for a VERY long time. He is the one responsible for turning us this way. However, those who conquer the conversion gain blue eyes and incredible intelligence. I myself, partially conquered over it.\"",
                                                            "choices": [],
                                                        },
                                                        {
                                                            "text": "Why are you guys all cooped up here?",
                                                            "outcome": "\"Well, we're all here because we currently aren't able to leave these sewers. As long as the scientist who roams these sewers is still present, we are unable to leave. That's the reason there are so many of us. Still, just because we're all in the same situation, doesn't mean we're all on the same side. Don't trust every rat you see, alright?\"",
                                                            "choices": [],
                                                        },
                                                        {
                                                            "text": "Whats with all of this toxic stuff in the sewers?",
                                                            "outcome": "\"Ahh, these sewers have been tainted by the toxic waste from the scientist that lives here. He's been doing his experiments for a long time, and the waste has built up immensely. Apparently, creatures can absorb this waste and become more powerful, but they'll lose any rationality they once had.\"",
                                                            "choices": [],
                                                        },
                                                        {
                                                            "text": "That's all I wanted to know, thanks for the cheese!",
                                                            "outcome": "\"You're welcome, I'm glad I could help out. Watch out for that scientist alright? Anywho, theres a tunnel in the back of this room, you can take that to leave.\"",
                                                            "choices": [
                                                                {
                                                                    "text": "Say your goodbyes and leave",
                                                                    "outcome": "Encounter ends",
                                                                    "choices": [],
                                                                },
                                                                {
                                                                    "text": "Actually, why don't you guys just fight the scientist? Surely you can just outnumber him, right?\"",
                                                                    "outcome": "\"Ah, makes sense you'd ask that. You see, the scientist must've already thought about that himself. He's constantly protected by an odor that paralyzes any rats who breathe it in. Additionally, he has his own army of rats he's controlling. Actually, let me give you something just in case you run into him. You see as his electric eyes glow brighter, you feel reinvigorated.\"",
                                                                    "choices": [
                                                                        {
                                                                            "text": "I see, well, thank you for everything!",
                                                                            "outcome": "Encounter ends",
                                                                            "choices": [],
                                                                        },
                                                                    ],
                                                                },
                                                            ],
                                                        },
                                                    ],
                                                },
                                            ],
                                        },
                                    ],
                                },
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
