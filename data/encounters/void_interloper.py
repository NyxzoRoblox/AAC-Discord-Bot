# Void Interloper (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Void_Interloper)

encounter = {
    "name": "Void Interloper",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Void_Interloper",
    "description": "You find yourselves face to face with a portal to the void. What will you do?",
    "choices": [
        {
            "text": "Move on from the scene",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the portal",
            "outcome": "The portal roars to life. Expanding and bubbling with a terrible aura, emerging from the devilish opening is a strange pale man. He charges forwards ready to face the party.",
            "choices": [
                {
                    "text": "Stand ready to face the man",
                    "outcome": "Initiate Combat: Nedyak",
                    "choices": [],
                },
            ],
        },
    ],
}
