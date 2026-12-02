# Strange Glyphs (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Strange_Glyphs)

encounter = {
    "name": "Strange Glyphs",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Strange_Glyphs",
    "description": "You find yourselves outside of a strange hut. What will you do?",
    "choices": [
        {
            "text": "Looks ominous..",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Examine the glyphs",
            "outcome": "You take a very close look at these glyphs... They definetely mean... Something...",
            "choices": [
                {
                    "text": "Follow the mana traces. (Elf)",
                    "outcome": "You correctly deciphered the glyphs, telling you to place your right hand on the first glyph and make a counterclockwise circle, leading you to some treasure!",
                    "choices": [
                        {
                            "text": "Take your treasure and leave.",
                            "outcome": "1x Relic of Shadows 100 Gold Encounter ends",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Try to decipher the glyphs",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -30% + (INT Stat * 2%) Minimum: 16 INT丨Guaranteed: 65 INT",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "You correctly deciphered the glyphs, telling you to place your right hand on the first glyph and make a counterclockwise circle, leading you to some treasure!",
                            "choices": [
                                {
                                    "text": "Take your treasure and leave.",
                                    "outcome": "1x Relic of Shadows 100 Gold Encounter ends",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "As you take a few ganders at the glyphs. You uhh... don't know what any of this means... Let's just put your hand on the third glyph and see what happens? After a bit of waiting, you hear a mechanism moving as the floor below you opens up, leading you right into a group of three kobolds.",
                            "choices": [
                                {
                                    "text": "Oh no!",
                                    "outcome": "Starts a fight with 3 kobolds",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Eh, whatever... Let's leave",
                    "outcome": "You walk away and leave the encounter.",
                    "choices": [],
                },
            ],
        },
    ],
}
