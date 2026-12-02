# Robot Graveyard (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Robot_Graveyard)

encounter = {
    "name": "Robot Graveyard",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Robot_Graveyard",
    "description": "Walking through the dungeon you notice a dark room in the mine littered with robotic corpses. What will you do?",
    "choices": [
        {
            "text": "Leave and find a new route.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Enter the scrapyard.",
            "outcome": "-",
            "choices": [
                {
                    "text": "Scavenge for pyrrhite.",
                    "outcome": "You break the robots apart, harvesting pyrrhite where you can. As you crack the head open on one of the bots, you find an odd necklace stashed inside! Gain: Ancient Pyrrhite Necklace 3x Pyrrhite Bar 4x Metal Scrap",
                    "choices": [],
                },
                {
                    "text": "Scavenge for wires.",
                    "outcome": "You pick through the bots, one by one, snatching wires here and there when you find a trinket amongst the robotic corpses! Gain: Circlet Of Wires 4x Stray Wires",
                    "choices": [],
                },
                {
                    "text": "Scavenge for oil.",
                    "outcome": "You drain the robots of any spare oil one by one, finding a couple vials of the precious black liquid. During your search you find a bottle of a different liquid, it seems magical in nature! Gain: Bottle of Concentrated Oil 3x Vial of Oil",
                    "choices": [],
                },
            ],
        },
    ],
}
