# Man in a Suit (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Man_in_a_Suit)

encounter = {
    "name": "Man in a Suit",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Man_in_a_Suit",
    "description": "As you trot through the forest, you notice something very very off... a man in a black suit stands a bit of the ways off the path. \"You can see me, can you?\" he exclaims. Your legs quiver, for some reason they aren't intent on moving away from the man and you approach him.",
    "choices": [
        {
            "text": "Ask the man who he is",
            "outcome": "That's not important right now. What's important is that there's something wrong with the world we're in. You can't explain exactly what it is but you feel it, and you've felt it your entire life. You live in a prison of your mind, and now comes the time to make the most important choice of your life.",
            "choices": [
                {
                    "text": "Stutter before the man's presence",
                    "outcome": "In my left hand I hold the blue potion. You can keep hold of everything you know and love, and live in blissful ignorance of the truth of the world. In my right hand I hold the red potion. If you take this you're going to give up on this meaningless world and come with me. That's right, we'll escape the matrix together. Well? Which do you choose?",
                    "choices": [
                        {
                            "text": "Choose the red potion",
                            "outcome": "Entire party gets kicked with the message: Welcome to the real world… Gain the Neo achievement",
                            "choices": [],
                        },
                        {
                            "text": "Choose the blue potion",
                            "outcome": "Without hesitation you take the blue potion from the man's hand and chug it. Any memory of the man that was just before you and the interaction you had just had fades completely.",
                            "choices": [
                                {
                                    "text": "Return back to the path",
                                    "outcome": "Gain the Energized effect.",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
