# Noctrian Ronin (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Noctrian_Ronin)

encounter = {
    "name": "Noctrian Ronin",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Noctrian_Ronin",
    "description": "After a long search you spy a dark shrine being formed in the dungeon by non other than the famous Noctrian Ronin Mizukari... What will you do?",
    "choices": [
        {
            "text": "Cease this dark ritual at once!",
            "outcome": "The Ronin snaps toward you, weapon in hand. \"Try and stop me, You will only fall on my blade...\" Mizukari speaks with a calm certainty",
            "choices": [
                {
                    "text": "Not Gonna Happen!",
                    "outcome": "You see the altar glow in the middle, as the dungeon around you starts to crack apart \"Now, drown in the abyss.\" Mizukari announces as water starts to rapidly flood the space.",
                    "choices": [
                        {
                            "text": "Face the Ronin",
                            "outcome": "Initiate Combat: Mizukari, Sunken Ronin",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Alright, we'll leave!",
                    "outcome": "Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Not my business.",
            "outcome": "Encounter ends.",
            "choices": [],
        },
    ],
}
