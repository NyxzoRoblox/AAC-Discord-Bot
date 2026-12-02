# Every game modifier file in data/modifiers.
# To add one: make its file in data/modifiers, then add it to both lists below.

from data.modifiers import (
    glass_soul,
    poverty,
    waning_evil,
)

modifier_list = [
    glass_soul.modifier,
    poverty.modifier,
    waning_evil.modifier,
]
