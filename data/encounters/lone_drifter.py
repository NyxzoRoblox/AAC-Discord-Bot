# Lone Drifter (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Lone_Drifter)

encounter = {
    "name": "Lone Drifter",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Lone_Drifter",
    "description": "A man sits alone next to a carriage within the dungeon. What will you do?",
    "choices": [
        {
            "text": "Approach the man",
            "outcome": "\"Howdy... You come by to learn the way of the west?\"",
            "choices": [
                {
                    "text": "Learn techniques from the west (Rogue → Drifter)",
                    "outcome": "Unlocks the Drifter subclass. (Requires Rogue) Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Accept a gift from the west",
                    "outcome": "1x Sand In a Bottle. Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Approach the drifter, weapons drawn.",
            "outcome": "\"Hmph, so you've come for the bounty huh? Well I don't plan to disappoint, draw when you're ready...\" The drifter says, moving his hand to his holster.",
            "choices": [
                {
                    "text": "Attack the Drifter.",
                    "outcome": "Initiate Combat: The Drifter",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Mind your business and leave",
            "outcome": "You walk away and leave the encouter.",
            "choices": [],
        },
    ],
}
