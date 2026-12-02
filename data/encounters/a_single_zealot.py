# A Single Zealot (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Single_Zealot)

encounter = {
    "name": "A Single Zealot",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Single_Zealot",
    "description": "A holy man sits alone amongst the corpses of several undead. What will you do?",
    "choices": [
        {
            "text": "Approach the priest",
            "outcome": "\"Hello, weary travelers. Have you come for help, or knowledge on how to cleanse this dungeon?\"",
            "choices": [
                {
                    "text": "Learn the knowledge (Priest → Zealot)",
                    "outcome": "Unlocks the Zealot subclass (Requires Priest) Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Ask for help",
                    "outcome": "40% MaxHP Heal 1x Healing Potion 1 Exhaustion cleansed Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Attack him for no reason",
            "outcome": "\"It seems you've chosen to be burned to ash. My life... for Auir.\" The flame in his hand flickers with intent.",
            "choices": [
                {
                    "text": "Attack the Zealot",
                    "outcome": "Initiate Combat: Zealot",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Mind your business and leave",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
    ],
}
