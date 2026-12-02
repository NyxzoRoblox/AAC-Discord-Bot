# A Dark Tomb (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Dark_Tomb)

encounter = {
    "name": "A Dark Tomb",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Dark_Tomb",
    "description": "As you pass through a particularly ancient looking section of the mine, you find yourselves face to face with an old dwarven tomb. What will you do?",
    "choices": [
        {
            "text": "Leave and find a new route.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Enter the tomb.",
            "outcome": "As you walk through the dark tomb, spotting treasures scattered around the dwarves resting spots, you hear a loud creak. Within moments, skeletons descend upon you, lead by one that exudes a powerful aura \"You have made an unpromted step.. To step into this most sacred place, with the intent to defile. For this, I sentence yee to be slain by I, Thanguard Plainarm.\"",
            "choices": [
                {
                    "text": "Face the Undead.",
                    "outcome": "Initiate Combat: Thanguard Plainarm and two Dwarven Skeleton",
                    "choices": [],
                },
            ],
        },
    ],
}
