# Every damage ability file in data/abilities.
# To add one: make its file in data/abilities, then add it to both lists below.

from data.abilities import (
    backstab,
    cross_slash,
    strike,
)

ability_list = [
    backstab.ability,
    cross_slash.ability,
    strike.ability,
]
