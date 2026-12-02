# Every patch file in data/patches.
# To add one: make its file in data/patches, then add it to both lists below.

from data.patches import (
    patch_0_3,
    patch_0_5_1,
    patch_0_5_2,
)

patch_list = [
    patch_0_3.patch,
    patch_0_5_1.patch,
    patch_0_5_2.patch,
]
