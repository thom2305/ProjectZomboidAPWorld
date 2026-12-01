from typing import TYPE_CHECKING

from worlds.generic.Rules import add_item_rule
from .Items import EXTREME_DRINKS, EXTREME_FOODS, EXTREME_ITEMS
from .Locations import MEDIA_BASE, MEDIA_MAX, KILL_BASE

if TYPE_CHECKING:
    from . import ProjectZomboidWorld

# Extreme mode, checks that can be done before dying of thirst
EARLY_KILLS = 50
EARLY_MEDIA = 10
EARLY_SKILLS = ["Axe", "Blunt", "SmallBlunt", "SmallBlade", "Spear", "Maintenance",
                "Sprinting", "Lightfooted", "Nimble", "Sneaking", "Foraging"]


def is_early(world: "ProjectZomboidWorld", location) -> bool:
    if location.address is None:
        return False
    if KILL_BASE < location.address <= KILL_BASE + 100:
        percent = (location.address - KILL_BASE) * world.options.MilestoneInterval.value
        return percent * world.options.KillsRequired.value / 100 <= EARLY_KILLS
    if MEDIA_BASE < location.address <= MEDIA_BASE + MEDIA_MAX:
        return location.address <= MEDIA_BASE + EARLY_MEDIA
    return location.name in [f"Skill: {skill} Level 1" for skill in EARLY_SKILLS]


def set_rules(world: "ProjectZomboidWorld"):
    player = world.player
    world.multiworld.completion_condition[player] = lambda state: state.has("Victory", player)

    for location in world.multiworld.get_locations(player):
        if not is_early(world, location):
            add_item_rule(location, lambda item: item.game != world.game or item.name not in EXTREME_ITEMS)

    if world.options.ExtremeMode.value:
        for location in world.multiworld.get_locations(player):
            if not is_early(world, location):
                location.access_rule = lambda state: (state.has_any(EXTREME_DRINKS, player)
                                                      and state.has_any(EXTREME_FOODS, player))
