# A Dark Mirror (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Dark_Mirror)

encounter = {
    "name": "A Dark Mirror",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Dark_Mirror",
    "description": "In a desolate room within the dungeon, a blackened mirror sits alone... What will you do?",
    "choices": [
        {
            "text": "Leave in silence.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Touch the mirror",
            "outcome": "As you go to place a hand on the mirror. Within an instant, you find yourself being sucked into it's murky black surface",
            "choices": [
                {
                    "text": "...",
                    "outcome": "After a moment, you're transported... elsewhere... Somewhere somehow outside of the dungeon, but also deep within it. A strange study, with what appears to be an old man within its walls.",
                    "choices": [
                        {
                            "text": "Approach the old man",
                            "outcome": "The figure notices you in an instant, quietly acknowledging your intrusion. \"Huh? A mortal? What is it you seek then, and be quick with it!\" The man says with a hiss.",
                            "choices": [
                                {
                                    "text": "Why are you here?",
                                    "outcome": "The man appears to mull over the question for a moment.\"I came here to catalog the rare necromancy being cast in this dungeon.\" The man says with an excited tone. \"The knowledge I gain here will help my people for ages to come\" The figure says cackling a bit.",
                                    "choices": [],
                                },
                                {
                                    "text": "Who are you?",
                                    "outcome": "As the man shuffles around his study he speaks not to but at you. \"My name is not easily spoken by man. he states with a condescending tone. \"Call me what you want Mortal, just recognize your place at all times.\" He says focusing in on you once more.",
                                    "choices": [
                                        {
                                            "text": "Can you grant me power?",
                                            "outcome": "The man looks slightly shocked for a moment before his expression resets to neutral. \"I can offer you, a place among my people.\" The man smirks as he speaks \"At a small price of course, for my research... the man says creeping toward you.",
                                            "choices": [
                                                {
                                                    "text": "Ready yourself",
                                                    "outcome": "Initiate Combat: The Master",
                                                    "choices": [],
                                                },
                                            ],
                                        },
                                    ],
                                },
                                {
                                    "text": "Do you know Marceline? (Necromancer)",
                                    "outcome": "The figure perks up for a moment.\"Yes, she was my most favored pupil!\" he states with an unexpected flare of passion. \"She is the heir to my grand library of necromantic knowledge.\" He says clearly proud of his choice in student.",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
