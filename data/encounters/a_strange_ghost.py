# A Strange Ghost (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Strange_Ghost)

encounter = {
    "name": "A Strange Ghost",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Strange_Ghost",
    "description": "On your trek through the dungeon, you spot a strange ghost. The candles snuff out as it floats by. What will you do?",
    "choices": [
        {
            "text": "Speak with the ghost",
            "outcome": "\"Oh hey man,\" the ghost says plainly. \"Could you do a lost soul a favor and gimme some ectoplasm?\"",
            "choices": [
                {
                    "text": "Hand over the ghostly material (1 Ectoplasm)",
                    "outcome": "\"Wow man, you're pretty alright, here take this bud.\" 1x Mysterious Key (Stash). Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Subjugate the spirit (Withered)",
                    "outcome": "With a shriek the spirit attempts to flee, but you are quick to act, palming the ghost and sealing its power within your own body. It leaves behind its ghastly material. 1x Wailing Ectoplasm (Stash) Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Say you don't have any",
                    "outcome": "\"That totally sucks, like thanks for like nothing.\" The ghost says, a little irked.",
                    "choices": [
                        {
                            "text": "Continue on your journey a little sad about the ghost's mean words",
                            "outcome": "Encounter ends.",
                            "choices": [],
                        },
                        {
                            "text": "Battle the ghost for your honor",
                            "outcome": "Initiate Combat: Lost Spirit",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Run from the ghost",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
        {
            "text": "Battle the ghost",
            "outcome": "Initiate Combat: Lost Spirit",
            "choices": [],
        },
    ],
}
