# Knight Caravan (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Knight's_Caravan)

encounter = {
    "name": "Knight Caravan",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Knight's_Caravan",
    "description": "You spot a decently sized camp with only a few knights currently resting within. One of them has already spotted you, what will you do?",
    "choices": [
        {
            "text": "Approach the knights",
            "outcome": "The one who spotted you speaks up. \"Welcome! Seeing as you've made your way into this dungeon, you're no slouch! Are you interested in learning a thing or two from yours truly?\"",
            "choices": [
                {
                    "text": "Reject the offer",
                    "outcome": "\"Hah! What a shame then. You've missed out on a once in a lifetime opportunity to learn from an expert!\" The knight general says, smiling. Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Challenge the caravan to combat.",
                    "outcome": "You hear the shredding of stone as his sword is ripped from the floor. \"Hah! We won't give you the chance to regret this foolish choice of yours!\" Initiate Combat: Two Knight Deputy and Knight General",
                    "choices": [],
                },
                {
                    "text": "Accept the knight's offer",
                    "outcome": "”Good! It seems like you know how to take a golden opportunity when it arises! Hah! You'd make a perfect knight you know, what do you think?\"",
                    "choices": [
                        {
                            "text": "Join the knights",
                            "outcome": "Unlocks the Knight subclass (Requires Warrior).",
                            "choices": [],
                        },
                        {
                            "text": "Train with the knights instead",
                            "outcome": "Encounter ends 2% Block Damage Reduction 1+ Stat Point",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Pay them no mind",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
