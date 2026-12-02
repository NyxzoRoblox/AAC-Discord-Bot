# Busted Caravan (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Busted_Caravan)

encounter = {
    "name": "Busted Caravan",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Busted_Caravan",
    "description": "You find yourselves peeking through the trees toward a caravan that seems to have been stranded in the middle of the forest. What will you do?",
    "choices": [
        {
            "text": "Approach the goblin caravan",
            "outcome": "\"Ah! Adventurers! Finally!\", The well dressed goblin shouts happily. \"Would you mind giving us a hand? We need an extra pair of muscle to help us repair the caravan. We've been stranded here for just over an hour and need to get to the village before nightfall\".",
            "choices": [
                {
                    "text": "Nah, they got it themselves",
                    "outcome": "\"Wow, kind of rude no?\" The goblin says, while attempting to maintain a smile.",
                    "choices": [
                        {
                            "text": "Continue your journey, having scorned the goblins",
                            "outcome": "You walk away and leave the encounter.",
                            "choices": [],
                        },
                        {
                            "text": "Battle the goblins for your honor.... and their loot",
                            "outcome": "Initiate combat: Goblin Noble and two Goblin Rifle Guard",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Help the goblins repair the caravan",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -10% + (STR Stat * 3.5%) Minimum: 3 STR丨Guaranteed: 32 STR Choose a player to repair the caravan (STR)",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "Transition to Succeed Str Check",
                            "choices": [],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "Transition to Fail Str Check",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Battle the goblins for their goods",
            "outcome": "Initiate combat: Goblin Noble and two Goblin Rifle Guard",
            "choices": [],
        },
        {
            "text": "Move on from the scene",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
