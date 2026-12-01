import logging
from BaseClasses import Item, ItemClassification
from .Types import ItemData, ProjectZomboidItem
from .Locations import (get_total_locations, SKILLS, BOOK_SKILLS, BOOK_VOLUMES,
                         ALL_POSITIVE_TRAITS, ALL_NEGATIVE_TRAITS, RECIPE_MAGAZINES, UNUSED_TRAITS)

XP_MULTIPLIER_TIERS = 5
SKILL_LEVEL_COPIES = 10

# Never reorder, IDs depend on it. Same names as APConsume.KINDS
EXTREME_KINDS = ["Water", "Other Drinks", "Canned Food", "Fruit and Vegetables", "Meat and Fish",
                 "Bread and Grains", "Snacks and Sweets", "Cooked Meals"]
EXTREME_DRINKS = [f"Unlock {k}" for k in EXTREME_KINDS[:2]]
EXTREME_FOODS = [f"Unlock {k}" for k in EXTREME_KINDS[2:]]
EXTREME_ITEMS = EXTREME_DRINKS + EXTREME_FOODS

# Never reorder, IDs depend on it
RECIPE_CATEGORIES = [
    "Armor", "Assembly", "Blacksmithing", "Blade", "Carpentry", "Carving", "Cooking", "Cookware",
    "Electrical", "Farming", "Fishing", "Furniture", "Glassmaking", "Knapping", "Masonry", "Medical",
    "Metalworking", "Miscellaneous", "Outdoors", "Pottery", "Repair", "Tailoring", "Tools",
    "Wall Coverings", "Weaponry", "Welding",
    "Packing", "Barricades",
    "Evolved",
]
# From apRecipeStatus() in game
RECIPE_TIER_COUNTS = {
    "Armor": 2, "Assembly": 5, "Blacksmithing": 5, "Blade": 5, "Carpentry": 5, "Carving": 5,
    "Cooking": 5, "Cookware": 5, "Electrical": 5, "Farming": 5, "Fishing": 1, "Furniture": 5,
    "Glassmaking": 4, "Knapping": 2, "Masonry": 5, "Medical": 5, "Metalworking": 5,
    "Miscellaneous": 5, "Outdoors": 5, "Pottery": 5, "Repair": 5, "Tailoring": 5, "Tools": 5,
    "Wall Coverings": 5, "Weaponry": 5, "Welding": 4,
    "Packing": 5, "Barricades": 3,
    "Evolved": 5,
}
assert list(RECIPE_TIER_COUNTS) != [] and set(RECIPE_TIER_COUNTS) == set(RECIPE_CATEGORIES)
from typing import List, Dict, TYPE_CHECKING

if TYPE_CHECKING:
    from . import ProjectZomboidWorld


def create_itempool(world: "ProjectZomboidWorld") -> List[Item]:
    itempool: List[Item] = []
    locked = 1

    fillers = [
        "Random Food","Random Cloth","Random Medic","Random Weapon",
        "Random Literature","Random Container","Random Drainable","Random Key",
        "Random Normal","Random Radio","Random Alarmclock","Random Moveable",
        "Random Weaponpart","Random Map","Random AlarmClockClothing",
        "Random Ammo","Random Tool","Random Explosives","Random Material",
        "Random Car Part","Random Gardening","Random Bag","Random Electronics",
    ]

    world.multiworld.get_location("Goal Reached", world.player).place_locked_item(
        create_item(world, "Victory"))


    total = get_total_locations(world)

    magazine_items = ([f"Magazine {mag}" for mag in RECIPE_MAGAZINES]
                      if world.options.EnableMagazineLocations.value == 1 else [])
    free = total - locked - len(magazine_items)

    extreme_items = list(EXTREME_ITEMS) if world.options.ExtremeMode.value == 1 else []
    free -= len(extreme_items)

    skill_items = [f"Progressive Skill {skill}" for skill in SKILLS for _ in range(SKILL_LEVEL_COPIES)]
    if len(skill_items) > free:
        logging.warning(f"[Project Zomboid] Only {free} free locations for {len(skill_items)} Progressive Skill "
                        f"items: a random subset is used, so you will not reach every skill level. "
                        f"Enable more locations (books, magazines, media, checks per skill).")
        world.random.shuffle(skill_items)
        skill_items = skill_items[:max(free, 0)]
    room = free - len(skill_items)

    trait_items = ([f"Trait {t}" for t, _ in ALL_POSITIVE_TRAITS if t not in UNUSED_TRAITS]
                   + [f"Trap {t}" for t, _ in ALL_NEGATIVE_TRAITS if t not in UNUSED_TRAITS])
    wanted_utility = utility_counts(world)
    utility_budget = max(room - len(trait_items), 0)
    utility_items: List[str] = []
    for name, n in fit_counts(wanted_utility, utility_budget).items():
        utility_items += [name] * n
    if sum(wanted_utility.values()) > len(utility_items):
        logging.warning(f"[Project Zomboid] Not enough room for all water/electricity items: "
                        f"{len(utility_items)} of {sum(wanted_utility.values())} are used.")
    room -= len(utility_items)

    if len(trait_items) > room:
        logging.warning(f"[Project Zomboid] Only {room} free slots for {len(trait_items)} trait/trap items: "
                        f"a random subset is used.")
        world.random.shuffle(trait_items)
        trait_items = trait_items[:max(room, 0)]
    room -= len(trait_items)

    extras = [f"Progressive {skill} Multiplier" for skill in SKILLS for _ in range(XP_MULTIPLIER_TIERS)]
    extras += [f"Progressive {cat} Recipes" for cat in RECIPE_CATEGORIES for _ in range(RECIPE_TIER_COUNTS[cat])]
    if len(extras) > room:
        logging.warning(f"[Project Zomboid] Only {room} free slots for {len(extras)} XP multiplier / recipe "
                        f"items: a random subset will be used. Enable more locations to fit them all.")
        world.random.shuffle(extras)
        extras = extras[:max(room, 0)]

    room -= len(extras)
    junk_items = ["Junk"] * min(world.options.JunkTrapCount.value, max(room, 0))

    for name in extreme_items + magazine_items + skill_items + utility_items + trait_items + extras + junk_items:
        itempool.append(create_item(world, name))
    for _ in range(room - len(junk_items)):
        itempool.append(create_item(world, world.random.choice(fillers)))

    return itempool


def utility_counts(world: "ProjectZomboidWorld") -> Dict[str, int]:
    """How many of each water / electricity item the chosen utility mode asks for.
    Mode 0: one permanent restore, several timed outages. Mode 1: several timed restores, one permanent loss.
    Mode 2: several timed restores and several timed outages."""
    o = world.options
    mode = o.UtilityMode.value
    return {
        "Water Supply":  1 if mode == 0 else o.WaterRestoreCount.value,
        "Electricity":   1 if mode == 0 else o.ElecRestoreCount.value,
        "Water Shutoff": 1 if mode == 1 else o.WaterTrapCount.value,
        "Power Outage":  1 if mode == 1 else o.ElecTrapCount.value,
    }


def fit_counts(wanted: Dict[str, int], budget: int) -> Dict[str, int]:
    """Scales the wanted counts down to fit the budget, keeping at least 1 of every kind while there is room."""
    total = sum(wanted.values())
    if total <= budget:
        return dict(wanted)
    kinds = [k for k, v in wanted.items() if v > 0]
    result = {k: (max(1, wanted[k] * budget // total) if wanted[k] > 0 else 0) for k in wanted}
    while sum(result.values()) > budget:
        biggest = max(result, key=lambda k: result[k])
        if result[biggest] <= 1 and sum(result.values()) > budget:
            break
        result[biggest] -= 1
    while sum(result.values()) > budget and kinds:
        result[kinds.pop()] = 0
    return result


def create_item(world: "ProjectZomboidWorld", name: str) -> Item:
    data = item_table[name]
    return ProjectZomboidItem(name, data.classification, data.ap_code, world.player)


_victory_item: Dict[str, ItemData] = {
    "Victory": ItemData(None, ItemClassification.progression),
}

# IDs 20050500-20050523 are retired, never reuse them
_filler_items: Dict[str, ItemData] = {
    "Random Food":               ItemData(20050001, ItemClassification.filler),
    "Random Cloth":              ItemData(20050002, ItemClassification.filler),
    "Random Medic":              ItemData(20050003, ItemClassification.filler),
    "Random Weapon":             ItemData(20050004, ItemClassification.filler),
    "Random Literature":         ItemData(20050006, ItemClassification.filler),
    "Random Container":          ItemData(20050008, ItemClassification.filler),
    "Random Drainable":          ItemData(20050009, ItemClassification.filler),
    "Random Key":                ItemData(20050010, ItemClassification.filler),
    "Random Normal":             ItemData(20050011, ItemClassification.filler),
    "Random Radio":              ItemData(20050012, ItemClassification.filler),
    "Random Alarmclock":         ItemData(20050013, ItemClassification.filler),
    "Random Moveable":           ItemData(20050014, ItemClassification.filler),
    "Random Weaponpart":         ItemData(20050015, ItemClassification.filler),
    "Random Map":                ItemData(20050016, ItemClassification.filler),
    "Random AlarmClockClothing": ItemData(20050017, ItemClassification.filler),
    "Random Ammo":               ItemData(20050018, ItemClassification.filler),
    "Random Tool":               ItemData(20050019, ItemClassification.filler),
    "Random Explosives":         ItemData(20050020, ItemClassification.filler),
    "Random Material":           ItemData(20050021, ItemClassification.filler),
    "Random Car Part":           ItemData(20050022, ItemClassification.filler),
    "Random Gardening":          ItemData(20050023, ItemClassification.filler),
    "Random Bag":                ItemData(20050024, ItemClassification.filler),
    "Random Electronics":        ItemData(20050025, ItemClassification.filler),
}

_junk_items: Dict[str, ItemData] = {
    "Junk": ItemData(20050026, ItemClassification.trap),
}

_skill_items: Dict[str, ItemData] = {
    f"Progressive Skill {skill}": ItemData(20050050 + idx, ItemClassification.progression)
    for idx, skill in enumerate(SKILLS)
}

_multiplier_items: Dict[str, ItemData] = {
    f"Progressive {skill} Multiplier": ItemData(20095000 + idx * 10, ItemClassification.useful)
    for idx, skill in enumerate(SKILLS)
}

_recipe_items: Dict[str, ItemData] = {
    f"Progressive {cat} Recipes": ItemData(20096000 + idx * 10, ItemClassification.useful)
    for idx, cat in enumerate(RECIPE_CATEGORIES)
}

_positive_trait_items: Dict[str, ItemData] = {
    f"Trait {trait}": ItemData(20050200 + idx, ItemClassification.useful)
    for idx, (trait, _) in enumerate(ALL_POSITIVE_TRAITS)
}

_negative_trait_items: Dict[str, ItemData] = {
    f"Trap {trait}": ItemData(20050300 + idx, ItemClassification.trap)
    for idx, (trait, _) in enumerate(ALL_NEGATIVE_TRAITS)
}

_magazine_items: Dict[str, ItemData] = {
    f"Magazine {mag}": ItemData(20050400 + idx, ItemClassification.useful)
    for idx, mag in enumerate(RECIPE_MAGAZINES)
}

_water_electric_items: Dict[str, ItemData] = {
    "Water Supply":      ItemData(20050600, ItemClassification.useful),
    "Electricity":       ItemData(20050601, ItemClassification.useful),
    "Water Shutoff":     ItemData(20050602, ItemClassification.trap),
    "Power Outage":      ItemData(20050603, ItemClassification.trap),
}

_extreme_items: Dict[str, ItemData] = {
    name: ItemData(20050700 + idx, ItemClassification.progression)
    for idx, name in enumerate(EXTREME_ITEMS)
}

item_table: Dict[str, ItemData] = {
    **_victory_item,
    **_filler_items,
    **_junk_items,
    **_skill_items,
    **_multiplier_items,
    **_recipe_items,
    **_positive_trait_items,
    **_negative_trait_items,
    **_magazine_items,
    **_water_electric_items,
    **_extreme_items,
}
