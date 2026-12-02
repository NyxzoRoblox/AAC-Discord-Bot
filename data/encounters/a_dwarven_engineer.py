# A Dwarven Engineer (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Dwarven_Engineer)

encounter = {
    "name": "A Dwarven Engineer",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Dwarven_Engineer",
    "description": "You stumble upon a puzzled looking dwarven engineeer, in the midst of crafting what appears to be a robot. What will you do?",
    "choices": [
        {
            "text": "Leave the dwarf alone.",
            "outcome": "You walk away and leave the encounter",
            "choices": [],
        },
        {
            "text": "Approach the dwarf.",
            "outcome": "As you approach the dwarf stands to attention, waving you over with a smile \"Oh hello! Are you lot engineers by chance? I've been looking for someone to help me make the final touches on this new model of defensive bot, but haven't found anybody good enough...\" The dwarf says with a sigh.",
            "choices": [
                {
                    "text": "I could help.",
                    "outcome": "\"Really? Oh thank the underking im saved! I need this thing done QUICK! Lets get started give me a hand laddie!\" The dwarf says jumping into action. This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -62.5% + (INT Stat * 2.5%) Minimum: 26 INT丨Guaranteed: 65 INT",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "With some well thought out alterations to the bot, you eventually get the thing up and running much to the dwarves surprise.",
                            "choices": [
                                {
                                    "text": "We did it!",
                                    "outcome": "\"I couldn't have done it without you laddie!\" The dwarf then gives the mech instructions, and immediately it aims its sights on you!",
                                    "choices": [
                                        {
                                            "text": "Huh? What's going on?!",
                                            "outcome": "\"YOU! You truly think I'm not aware of what you've done? These mines are completely closed off to outsiders. So if you're here, you must've killed my comrades!\" The mech charges at you, with the dwarf at its side! Initiate Combat: Dwarven Blaster and Tampered Bot",
                                            "choices": [],
                                        },
                                    ],
                                },
                            ],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "After a short while working on the robot, eventually you think you have it right! With a zap here and a spark there the metal husk, much to your dismay, explodes! The dwarf is also caught in the blast. As the smoke clears, he's nowhere to be seen.",
                            "choices": [
                                {
                                    "text": "Stumble away.",
                                    "outcome": "-10 HP 3 Fire",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Nope can't do it.",
                    "outcome": "Encounter ends",
                    "choices": [],
                },
            ],
        },
    ],
}
