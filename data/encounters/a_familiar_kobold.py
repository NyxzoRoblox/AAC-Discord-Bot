# A Familiar Kobold (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Familiar_Kobold)

encounter = {
    "name": "A Familiar Kobold",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Familiar_Kobold",
    "description": "Wandering through the forest, you find a familiar Kobold looking rather puzzled as he sits alone in a small clearing within the forest.",
    "choices": [
        {
            "text": "Approach the Kobold",
            "outcome": "\"AH! Hail adventurer, how has your journey been treating you? I hope well, I have had no such luck as of late I fear...\" The noble Kobold says, looking a bit glum.",
            "choices": [
                {
                    "text": "What's wrong?",
                    "outcome": "\"Well, I came here searching for adventure in order to make the Magliqer proud when she heard another tale of the Amazing Zatt's grand adventures... But, I just am not sure what would make for a grand enough tale, this forest is rather bland in comparison to the amazing places I have journeyed!\" Zatt says, getting excited as he details his very unique problems.",
                    "choices": [
                        {
                            "text": "Have you tried the dungeon up ahead?",
                            "outcome": "\".....\" The kobold looks at you with a stumped expression, his head tilting as he seems to ponder what you have just suggested. \"WHY THAT IS JUST PERFECT ADVENTURER!!!!!!\" He says, exploding into a joyful jig. \"How I hadn't thought of that before I will never know, but even I, the Amazing Zatt, occasionally fall flat when it comes to planning haha! I'll set off right now!\" Zatt says with an incredibly eager look on his face.",
                            "choices": [
                                {
                                    "text": "Happy to help, Zatt",
                                    "outcome": "\"My friend, you have done me a great service today, we shall meet again and when we do I hope it is as allies in the fray of glorious battle!\" He says with a more serious tone. \"The Grand Magliqer shall be so pleased with me and my stories she might even make me some treats again! I simply cannot wait!\" Zatt says, wandering off in a random direction, hopefully toward the dungeon you think to yourselves. As he does, he leaves behind a couple stray scales and a small gem!",
                                    "choices": [
                                        {
                                            "text": "Take the gifts and leave",
                                            "outcome": "2x Red Scale (Stash) 1x Gemstone (Stash) Encounter ends.",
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
        {
            "text": "Move on from the scene",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
    ],
}
