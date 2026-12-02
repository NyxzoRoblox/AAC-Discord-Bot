# An Ancient Envoy (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/An_Ancient_Envoy)

encounter = {
    "name": "An Ancient Envoy",
    "url": "https://anaveragecampaign.miraheze.org/wiki/An_Ancient_Envoy",
    "description": "As you wander down an old hallway, the normal torchlight that lets you explore fades into a deep crimson glow that invites you onward.",
    "choices": [
        {
            "text": "Continue onward",
            "outcome": "As you make your way forward, eventually, you find yourself at a small camp. \"Hmm. An underblood approachessss ussss?\" a masked man hisses as you arrive.",
            "choices": [
                {
                    "text": "We have come for an audience",
                    "outcome": "\"Intriguing. But ultimately, it is quite disrespectful for you to enter this place without so much as kneeling before you speak.\" The camp's presumed leader speaks, a dark elegance dancing across his words.",
                    "choices": [
                        {
                            "text": "We had no clue, sir",
                            "outcome": "\"Well, allow me to educate you, underblood.\" His words come out as if each is its own insult. \"I am an envoy of Clan Nox, and the best connection to it an underblood like YOU would ever get close to.\" The vampire says with an obvious feeling of pride.",
                            "choices": [
                                {
                                    "text": "Make a pact (Bloodkin → Proletarius Nox)",
                                    "outcome": "Becomes the Proletarius Nox subclass advancement (Requires Bloodkin Warlock Encounter ends.",
                                    "choices": [],
                                },
                                {
                                    "text": "Reject the offer",
                                    "outcome": "Encounter ends.",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Try to make a run for it",
                            "outcome": "\"Trying to leave while I'm talking? It truly seems your ignorance knows no bounds. Let me educate you about our traditions, underblood...\"",
                            "choices": [
                                {
                                    "text": "A fight's inevitable",
                                    "outcome": "Initiate Combat: Felix and Faust",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Why have you come here?",
                    "outcome": "\"A silly question, I have no reason to explain myself to you, underblood. But, out of mercy I suppose I will explain.\" The man says as he presses his hand to his head, clearly irritated.",
                    "choices": [
                        {
                            "text": "Listen on...",
                            "outcome": "\"We are descendants of the Nox clan. Come to this wretches place on orders from our lord.\" He explains with a sense of reverence. \"The worms who tend to this filthy place have been getting closer to finding their way through that door at the end of this all. And we have been sent to be here when that path opens...\"",
                            "choices": [
                                {
                                    "text": "...",
                                    "outcome": "Loops back to the start of the encounter",
                                    "choices": [],
                                },
                                {
                                    "text": "Turn around and leave",
                                    "outcome": "You walk away and leave the encounter.",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Turn around and leave",
                            "outcome": "\"Trying to leave while I'm talking? It truly seems your ignorance knows no bounds. Let me educate you about our traditions, underblood...\" Initiate Combat: Felix and Faust",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Leave while you can",
                    "outcome": "You exit the scene without issue. Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Leave this place",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
    ],
}
