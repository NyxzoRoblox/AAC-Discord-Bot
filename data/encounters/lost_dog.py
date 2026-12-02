# Lost Dog (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Lost_Dog)

encounter = {
    "name": "Lost Dog",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Lost_Dog",
    "description": "As you wander the sewer, you spot an odd and slightly unkempt dog wandering the damp sewers. What will you do?",
    "choices": [
        {
            "text": "Ignore the animal.",
            "outcome": "You walk away and leave the encounter",
            "choices": [],
        },
        {
            "text": "Approach the dog.",
            "outcome": "As you approach the dog it cowers, ready to flee. It seems like you might be able to convince it you mean no harm with some finesse.",
            "choices": [
                {
                    "text": "Try and calm the dog down.",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = 5% + (CHA Stat * 1.5%) Minimum: 0 CHA STR丨Guaranteed: 64 CHA",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "As you reach out to the dog and attempt to make contact, it seems to hone in on your intent to help, leaping into you arms.",
                            "choices": [
                                {
                                    "text": "Take the dog and leave",
                                    "outcome": "1x Lost Dog (Stash) Homeless Man's Best Friend achievement (Unlocks the As One boon). Encounter ends",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "3 Bleed As you reach out to the dog, it snaps, launching a series of aggressive bites before scurrying off.",
                            "choices": [
                                {
                                    "text": "Leave with your newfound injuries",
                                    "outcome": "Encounter ends",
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
