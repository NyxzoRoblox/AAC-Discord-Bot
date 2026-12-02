# A Powerful Stranger (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Powerful_Stranger)

encounter = {
    "name": "A Powerful Stranger",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Powerful_Stranger",
    "description": "A man is seen training with wooden dummies. Several large swords can be seen skewering them. What will you do?",
    "choices": [
        {
            "text": "Mind your business and leave.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the man.",
            "outcome": "\"Hello there, are you travelers?\" The man says with a thunderous voice. \"We don't get many of those around here anymore, if you want I can teach you how to wield swords like this one!\"",
            "choices": [
                {
                    "text": "Pay attention to his teachings",
                    "outcome": "Unlocks the Rampager subclass (Requires Warrior).",
                    "choices": [],
                },
                {
                    "text": "Train alongside the man",
                    "outcome": "The encounter ends. Permanently gain 1 Stat Point and 1.5% Block Chance.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Approach the man weapons drawn",
            "outcome": "\"I see... So you're brigands, i'll see to it you leave this forest undisturbed, have at you!\" The man says, pointing his sword at you.",
            "choices": [
                {
                    "text": "Attack the old man",
                    "outcome": "Initiate Combat: The Hero.",
                    "choices": [],
                },
            ],
        },
    ],
}
