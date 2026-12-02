# Travelling Bard (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Travelling_Bard)

encounter = {
    "name": "Travelling Bard",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Travelling_Bard",
    "description": "You spot a group of travelers gathered around a Bard. What will you do?",
    "choices": [
        {
            "text": "Approach the group",
            "outcome": "\"Hail! Looking for some tutoring? I'm not too busy with these jokers to teach you!\" The Bard says with a gleam in his eye, he seems almost too eager to share his trade with others.",
            "choices": [
                {
                    "text": "Become a Bard of Valor",
                    "outcome": "Unlocks the Bard of Valor subclass (Requires Bard).",
                    "choices": [],
                },
                {
                    "text": "Reject the offer, but stay and listen to his tales.",
                    "outcome": "Restores 40% Max HP and grants the Energized effect for 1 turn.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Mind your business and leave",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Ambush the group",
            "outcome": "\"Huh?!?!?! You want to fight us?!\" The bard says as the brigands stand to attention readying their weapons.",
            "choices": [
                {
                    "text": "Attack the camp",
                    "outcome": "Initiate Combat: Yordini, Brigrand Bladesman, and Brigand Shieldbreaker.",
                    "choices": [],
                },
            ],
        },
    ],
}
