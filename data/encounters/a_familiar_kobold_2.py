# A Familiar Kobold! (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Familiar_Kobold!)

encounter = {
    "name": "A Familiar Kobold!",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Familiar_Kobold!",
    "description": "As you make your way through the dungeon, you hear the clashing of metal and something brittle not far ahead. \"HAHA BACK ABOMINATIONS!\" a familiar voice shouts as you approach.",
    "choices": [
        {
            "text": "What's happening!",
            "outcome": "\"Hmph! Ah, my adventuring pals! You've come to join the fray then? Quick, help me defeat this horde, the battle is still fresh!\" The Amazing Zatt shouts between clashes with the hulking undead he finds himself surrounded by. You feel it would be wrong not to lend a hand.",
            "choices": [
                {
                    "text": "Join the battle",
                    "outcome": "\"You get those lot! And I shall cleave my way through this section,\" Zatt says pointing at a mass of the undead. \"We shall not fall here, I swear that to you on my honor as a son of the Grand Dragon Magliqer!\" The heroic knight says heading toward his section of undead, his confidence filling you with determination.",
                    "choices": [
                        {
                            "text": "...",
                            "outcome": "Initiate Combat: Skeleton, Death Knight, Lost Spirit, Zombie",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
