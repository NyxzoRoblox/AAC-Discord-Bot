# Nightstalker (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Nightstalker)

encounter = {
    "name": "Nightstalker",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Nightstalker",
    "description": "You spy an odd man standing over the body of a slain elf. what will you do?",
    "choices": [
        {
            "text": "Mind your business and leave.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the man.",
            "outcome": "\"So, you're not here to take me in?\" The man says with an odd confusion plaguing his tone. \"These guys thought they could get the drop on me, nearly took me out. But I was quicker. Here, in exchange for you looking the other way, I can teach you my ways...",
            "choices": [
                {
                    "text": "Learn the way of the Gloom Stalker",
                    "outcome": "Unlocks the Gloom Stalker subclass (Requires Ranger).",
                    "choices": [],
                },
                {
                    "text": "Take note of the dead elf instead",
                    "outcome": "Encounter ends Gain 16+ Gold",
                    "choices": [],
                },
            ],
        },
        {
            "text": "You're under arrest for the murder of this elf!",
            "outcome": "\"Hmph, I see. Action first words later... You won't take me alive, I know how these things go...\" The elf says limping into a battle stance. Initiate Combat: Nightstalker",
            "choices": [],
        },
    ],
}
