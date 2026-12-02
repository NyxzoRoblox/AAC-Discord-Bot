# Potion Seller (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Potion_Seller)

encounter = {
    "name": "Potion Seller",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Potion_Seller",
    "description": "You find yourselves outside of a strange hut. What will you do?",
    "choices": [
        {
            "text": "Move on from the scene",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the strange hut",
            "outcome": "\"You must be a traveler then?\". The woman says with a scoff. \"I'll give you a trial potion, but be wary, my potions are too strong for you traveler. As I fear you are TOO WEAK to handle MY strongest potions traveler\".",
            "choices": [
                {
                    "text": "Well I didn't want one of your strongest potion anyway!",
                    "outcome": "\"Heh, as if a WEAK traveler such as yourself wouldn't want one of MY potions. Take it I INSIST. And you'll see I wasn't lying!\" The potion seller says annoyed. Gain 1x Potion Seller's Masterpiece.",
                    "choices": [
                        {
                            "text": "Continue on your journey, potion in hand",
                            "outcome": "You walk away and leave the encounter.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "B-But potion seller. I'm going into battle and I need your strongest potion!",
                    "outcome": "\"You don't know what you ask traveler. MY strongest potions would kill a DRAGON let alone a man. You need a seller that sells weaker potions.\" The potion seller says with a devious grin. \"But... I pity you traveler, so I SHALL give you my very WEAKEST potion\". Gain 1x Minor Healing Potion.",
                    "choices": [
                        {
                            "text": "Take your weak potion and leave",
                            "outcome": "You walk away and leave the encounter.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Leave the hut in disgrace",
                    "outcome": "You walk away and leave the encounter.",
                    "choices": [],
                },
                {
                    "text": "What if I helped you make the potions?",
                    "outcome": "\"Hmph, you wish to become my apprentice? Very well, show me what you can do then.\" The potion seller says eager to witness your skills, as they step back from the cauldron.",
                    "choices": [
                        {
                            "text": "Step up and start brewing your very own masterpiece",
                            "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = 20% + (INT Stat * 4%) Minimum: 0 INT丨Guaranteed: 20 INT Choose the player to do the potion crafting (INT)",
                            "choices": [
                                {
                                    "text": "If Skill Check = Success",
                                    "outcome": "Transition to Succeed Int Check.",
                                    "choices": [],
                                },
                                {
                                    "text": "If Skill Check = Fail",
                                    "outcome": "Transition to Fail Int Check.",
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
