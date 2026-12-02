# A Travelling Necromancer (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Travelling_Necromancer)

encounter = {
    "name": "A Travelling Necromancer",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Travelling_Necromancer",
    "description": "You spot a strange woman pondering to herself. She seems to be accompanied by two undead.",
    "choices": [
        {
            "text": "Speak with the woman",
            "outcome": "\"Oh, uhh hello!\" the woman says in an unexpectedly cheerful tone. \"It has been some time since I've seen living people down here. What are you looking for?\"",
            "choices": [
                {
                    "text": "Ask for tutelage",
                    "outcome": "\"Well, I suppose if you insist I could teach you my ways, but it won't do you any good unless you're already magically inclined! Plus, there is a price to pay with this kind of magic!\" The woman says, eager to begin lessons.",
                    "choices": [
                        {
                            "text": "This is gonna take a while...",
                            "outcome": "After putting on a pair of glasses, she begins explaining the different means of performing necromancer. Most of the lesson is incredibly boring, and quite hard to understand. Seeing this, she offers you a vague deal in exchange for her knowledge. Do you accept?",
                            "choices": [
                                {
                                    "text": "Accept her offer (Mage ➜ Necromancer)",
                                    "outcome": "Unlocks the Necromancer subclass (Requires Mage)",
                                    "choices": [],
                                },
                                {
                                    "text": "Deny her offer",
                                    "outcome": "Encounter ends",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Attack the creepy lady",
                    "outcome": "\"You seek to end me? Very well, you wouldn't be the first close minded zealot I've had to slay.\" The woman says as her thrall take a defensive stance before her.\" Initiate Combat: Necromancer Marceline, Zombie and Skeleton",
                    "choices": [],
                },
                {
                    "text": "Seek information on the dungeon",
                    "outcome": "\"Im afraid I don't know much about the dungeon either. The woman says with a look of slight disappointment. But, if you're looking to go deeper, the bone drake will be what blocks your pass.\"",
                    "choices": [
                        {
                            "text": "Huh?",
                            "outcome": "Yes, the bone drake is an undead construct made to guard the deeper levels of the dungeon. Eliminating it is your only way to go any further.",
                            "choices": [
                                {
                                    "text": "Continue your journey.",
                                    "outcome": "Encounter ends.",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Avoid the creepy lady and her ghouls",
            "outcome": "You leave the scene.",
            "choices": [],
        },
    ],
}
