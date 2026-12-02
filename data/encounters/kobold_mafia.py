# Kobold Mafia (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Kobold_Mafia)

encounter = {
    "name": "Kobold Mafia",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Kobold_Mafia",
    "description": "You spy an oddly Kobold shaped door not too disimilar from the one that leads to the Den... What will you do?",
    "choices": [
        {
            "text": "Flee",
            "outcome": "Encounter ends.",
            "choices": [],
        },
        {
            "text": "We know you're in there!",
            "outcome": "In an instant the door busts open, Kobolds spilling out. \"YOU WONT TAKE US ALIVE!\" They shout.",
            "choices": [
                {
                    "text": "Face the Mafia.",
                    "outcome": "Initiate Combat: Antonio Seven Scales and Obsidian Slugger",
                    "choices": [],
                },
            ],
        },
    ],
}
