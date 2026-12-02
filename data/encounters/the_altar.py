# The Altar (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Altar)

encounter = {
    "name": "The Altar",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Altar",
    "description": "You come across a statue standing in shallow water, it sits alone and emanates a radiant glow. There seems to be a placard dedicated to the statue. What will you do?",
    "choices": [
        {
            "text": "Pay the altar no mind.",
            "outcome": "You walk away and leave the encounter",
            "choices": [],
        },
        {
            "text": "Inspect the placard closely.",
            "outcome": "The Placard is chisled with ancient scriptures nearly impossible to decipher. Although, investigating the placard provokes something within you. You feel something could be gained from communing with the statue.",
            "choices": [
                {
                    "text": "Kneel before the statue.",
                    "outcome": "As you kneel before the altar, you sense a tingling satisfaction roll down your spine as a mystical force barges into your body. For better or worse. Gain 1 Stat Point",
                    "choices": [
                        {
                            "text": "Continue on your journey",
                            "outcome": "Encounter ends",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Pray to the statue, asking for power.",
                    "outcome": "This option is a skill check. Its success chance depends on how much of the required stat the chosen player has. Success Chance = -75% + (FTH Stat * 1.5%) Minimum: 51 FTH丨Guaranteed: 117 FTH",
                    "choices": [
                        {
                            "text": "If Skill Check = Success",
                            "outcome": "As you kneel before the ancient statue, your words echo through the silent chamber. A faint, joyous chuckle reverberates from the statue. A surge of warm energy courses through your body. The large \"orb\" glows front of you as your conviction is rewarded. Gain 3 Stat Points",
                            "choices": [
                                {
                                    "text": "Continue on your journey",
                                    "outcome": "Encounter ends",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "If Skill Check = Fail",
                            "outcome": "Your voice trembles as you kneel before the altar. Shadows twist and coil, whispering secrets you cannot comprehend. It feels like an eternity but afterwards, nothing seems to happen, as the altar lies there, dormant.",
                            "choices": [
                                {
                                    "text": "Continue on your journey.",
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
