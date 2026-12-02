# Strange Rocks (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Strange_Rocks)

encounter = {
    "name": "Strange Rocks",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Strange_Rocks",
    "description": "As you make your way through the mines, you stop upon some oddly shaped rocks, adorned with colorful crystals. They seem to be untouched by dwarven miners, a strange sight indeed. What will you do?",
    "choices": [
        {
            "text": "Inspect the rocks further.",
            "outcome": "As you approach and make contact with the rocks, they rise and take shape. Golems, a brood of them amass in front of you. And before you know it, they begin their assault.",
            "choices": [
                {
                    "text": "Attack!",
                    "outcome": "Initiate Combat: Rock Golem Alpha and two Rock Golem Hatchling",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Leave the odd rocks alone.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
