# An Upside Down Individual (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/An_Upsidedown_Individual)

encounter = {
    "name": "An Upside Down Individual",
    "url": "https://anaveragecampaign.miraheze.org/wiki/An_Upsidedown_Individual",
    "description": "A strange man hangs upside down from a tree nearby. What will you do?",
    "choices": [
        {
            "text": "Stear clear of the tree and leave.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the strange man.",
            "outcome": "\"Sup... I'm feeling a bit peckish so its good you showed up to be honest...\" The man says with a low calm tone. \"But hey, I'm a fair and normal guy. I'll give you something in return if you wanna donate some blood...",
            "choices": [
                {
                    "text": "What kind of offer?",
                    "outcome": "\"Well here's the deal friend.\" The stranger says with hungry eyes. \"I'll make you stronger in return for some of your blood. Just a little, you won't even miss it I promise!\"",
                    "choices": [
                        {
                            "text": "Allow him to take some of your blood",
                            "outcome": "Unlocks the Bloodkin Warlock subclass (Requires) Mage -10 HP and +2 Stat Points (No HP loss if Vampiric Bloodline is equipped)",
                            "choices": [],
                        },
                        {
                            "text": "Reject the offer",
                            "outcome": "You walk away and leave the encounter",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Attack the strange man",
                    "outcome": "As you approach the tree to attack the man with the intent to battle. He descends on his own, revealing his true form at once as the creature prepares to battle.",
                    "choices": [
                        {
                            "text": "Face the vampire...",
                            "outcome": "Initiate combat: Ancient Vampire.",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
