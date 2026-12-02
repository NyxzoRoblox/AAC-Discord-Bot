# The Den (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Den)

encounter = {
    "name": "The Den",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Den",
    "description": "You come across a door guarded by a man in a suit. What will you do?",
    "choices": [
        {
            "text": "Quickly pass the man and the door.",
            "outcome": "Encounter ends.",
            "choices": [],
        },
        {
            "text": "Approach the doorman.",
            "outcome": "Eh? You some kinda adventurers huh? The doorman says with a smug tone. You still gotta pay if you wanna get in bub so fork up 100 gold or get lost..",
            "choices": [
                {
                    "text": "Go back the way you came",
                    "outcome": "Encounter end.",
                    "choices": [],
                },
                {
                    "text": "Fork over the gold (100 Gold)",
                    "outcome": "-100 Gold Entering the establishment, you get a sense of class, as men in suits discuss business matters at round tables. Real official stuff. You approach the man at the counter, and he asks what you want.",
                    "choices": [],
                },
                {
                    "text": "Slide a banana peel underneath the doorman (requires a Banana Peel)",
                    "outcome": "-",
                    "choices": [],
                },
                {
                    "text": "Nobody makes you pay",
                    "outcome": "Initiate Combat: Mafioso",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Assault the doorman.",
            "outcome": "Initiate Combat: Mafioso",
            "choices": [],
        },
    ],
}
