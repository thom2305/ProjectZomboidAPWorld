from typing import Dict, List, Tuple, TYPE_CHECKING
from .Types import LocData

if TYPE_CHECKING:
    from . import ProjectZomboidWorld

# Never reorder, IDs depend on it
SKILLS = [
    "Axe", "Blunt", "SmallBlunt", "LongBlade", "SmallBlade", "Spear", "Maintenance",
    "Aiming", "Reloading",
    "Carpentry", "Carving", "Cooking", "Electricity", "Glassmaking",
    "FlintKnapping", "Masonry", "Blacksmith", "Mechanics", "Pottery", "Tailoring", "MetalWelding",
    "Farming", "Husbandry", "Butchering",
    "Fitness", "Strength", "Lightfooted", "Nimble", "Sprinting", "Sneaking",
    "Fishing", "Foraging", "Tracking", "Trapping", "Doctor",
]

BOOK_SKILLS = {
    "Aiming": "Aiming", "Reloading": "Reloading",
    "LongBlade": "LongBlade", "Maintenance": "Maintenance",
    "Blacksmith": "Blacksmith", "Carpentry": "Carpentry", "Carving": "Carving",
    "Cooking": "Cooking", "Electricity": "Electrician", "Glassmaking": "Glassmaking",
    "FlintKnapping": "FlintKnapping", "Masonry": "Masonry", "Mechanics": "Mechanic",
    "Pottery": "Pottery", "Tailoring": "Tailoring", "MetalWelding": "MetalWelding",
    "Farming": "Farming", "Husbandry": "Husbandry", "Butchering": "Butchering",
    "Doctor": "FirstAid", "Fishing": "Fishing", "Foraging": "Foraging",
    "Tracking": "Tracking", "Trapping": "Trapping",
}
BOOK_VOLUMES = 5

# Never reorder these lists, IDs depend on it, only append to EXTRA_*
POSITIVE_TRAITS: List[Tuple[str, int]] = [
    ("adrenalinejunkie", 4), ("artisan", 2), ("athletic", 10), ("baseballplayer", 4),
    ("blacksmith", 6), ("brave", 4), ("brawler", 6), ("cook", 3), ("crafty", 3),
    ("dextrous", 2), ("eagleeyed", 4), ("fasthealer", 6), ("fastlearner", 6),
    ("fastreader", 2), ("firstaid", 2), ("fishing", 4), ("fit", 6), ("formerscout", 6),
    ("gardener", 2), ("graceful", 4), ("gymnast", 5), ("handy", 8), ("herbalist", 4),
    ("hiker", 5), ("hunter", 8), ("inconspicuous", 4), ("inventive", 2), ("irongut", 2),
    ("jogger", 4), ("keenhearing", 6), ("lighteater", 2), ("lowthirst", 2), ("mason", 2),
    ("mechanics", 3), ("needslesssleep", 3), ("nightvision", 3), ("nutritionist", 2),
    ("organized", 4), ("outdoorsman", 2), ("resilient", 4), ("speeddemon", 1),
    ("stout", 6), ("strong", 10), ("tailor", 4), ("thickskinned", 8),
    ("whittler", 2), ("wildernessknowledge", 8),
]

NEGATIVE_TRAITS: List[Tuple[str, int]] = [
    ("agoraphobic", -4), ("allthumbs", -2), ("asthmatic", -5), ("claustrophobic", -4),
    ("clumsy", -2), ("conspicuous", -4), ("cowardly", -2), ("deaf", -12),
    ("disorganized", -6), ("feeble", -6), ("hardofhearing", -4), ("heartyappetite", -4),
    ("hemophobic", -5), ("highthirst", -2), ("illiterate", -10), ("insomniac", -6),
    ("needsmoresleep", -4), ("pacifist", -5), ("pronetoillness", -4), ("shortsighted", -2),
    ("slowhealer", -3), ("slowlearner", -6), ("slowreader", -2), ("smoker", -3),
    ("sundaydriver", -1), ("thinskinned", -8), ("unfit", -10), ("weak", -10),
    ("weakstomach", -2), ("weightgain", -2), ("weightloss", -2),
]

EXTRA_POSITIVE_TRAITS: List[Tuple[str, int]] = [
    ("target_shooter", 5), ("tinkerer", 4),
    ("axeman", 0), ("burglar", 0), ("desensitized", 0), ("marksman", 0), ("nightowl", 0),
]
EXTRA_NEGATIVE_TRAITS: List[Tuple[str, int]] = [("out of shape", -6)]

ALL_POSITIVE_TRAITS: List[Tuple[str, int]] = POSITIVE_TRAITS + EXTRA_POSITIVE_TRAITS
ALL_NEGATIVE_TRAITS: List[Tuple[str, int]] = NEGATIVE_TRAITS + EXTRA_NEGATIVE_TRAITS

# Not in the pool, IDs stay reserved
UNUSED_TRAITS = {
    "artisan", "baseballplayer", "blacksmith", "brawler", "inventive", "mechanics", "tailor", "target_shooter", "tinkerer",
    "crafty", "fastlearner", "pacifist", "slowlearner",
    "athletic", "fit", "stout", "strong", "feeble", "weak", "unfit", "out of shape",
    "illiterate",
}

TRAIT_LOCATION_ORDER: List[Tuple[str, int]] = (
    POSITIVE_TRAITS + NEGATIVE_TRAITS + EXTRA_POSITIVE_TRAITS + EXTRA_NEGATIVE_TRAITS)

# Only append, IDs depend on the order
RECIPE_MAGAZINES: List[str] = [
    "SmithingMag1","SmithingMag2","SmithingMag3","SmithingMag4","SmithingMag5",
    "SmithingMag6","SmithingMag7","SmithingMag8","SmithingMag9","SmithingMag10","SmithingMag11",
    "ArmorMag1","ArmorMag2","ArmorMag3","ArmorMag4","ArmorMag5","ArmorMag6","ArmorMag7",
    "CookingMag1","CookingMag2","CookingMag3","CookingMag4","CookingMag5","CookingMag6",
    "ElectronicsMag1","ElectronicsMag2","ElectronicsMag3","ElectronicsMag4","ElectronicsMag5",
    "EngineerMagazine1","EngineerMagazine2","EngineerMagazine3",
    "FarmingMag1","FarmingMag2","FarmingMag3","FarmingMag4","FarmingMag5",
    "FarmingMag6","FarmingMag7","FarmingMag8","FarmingMag9",
    "FishingMag1","FishingMag2",
    "GlassmakingMag1","GlassmakingMag2","GlassmakingMag3",
    "HempMag1","HerbalistMag",
    "HuntingMag1","HuntingMag2","HuntingMag3","HuntingMag4",
    "KeyMag1","KnittingMag1","KnittingMag2",
    "MechanicMag1","MechanicMag2","MechanicMag3",
    "MetalworkMag1","MetalworkMag2","MetalworkMag3","MetalworkMag4",
    "PrimitiveToolMag1","PrimitiveToolMag2","PrimitiveToolMag3",
    "TailoringMag1","TailoringMag2","TailoringMag3","TailoringMag4","TailoringMag5",
    "TailoringMag6","TailoringMag7","TailoringMag8","TailoringMag9","TailoringMag10",
    "TrickMag1","TrickMag2",
    "WeaponMag1","WeaponMag2","WeaponMag3","WeaponMag4","WeaponMag5","WeaponMag6","WeaponMag7",
    "RadioMag1","RadioMag2","RadioMag3",
]

KILL_BASE  = 20050000
SKILL_BASE = 20051000
BOOK_BASE  = 20090000
# Retired bases (TRAIT, UTIL) stay reserved
TRAIT_BASE = 20091000
MAG_BASE   = 20092000
MEDIA_BASE = 20093000
UTIL_BASE  = 20094000
MEDIA_MAX  = 709


def get_location_table(world: "ProjectZomboidWorld") -> Dict[str, LocData]:
    table = {"Goal Reached": LocData(None, "Menu")}

    if world.options.EnableKillGoal.value == 1:
        interval = world.options.MilestoneInterval.value
        for i in range(1, 100 // interval + 1):
            pct = i * interval
            if pct > 100: break
            table[f"Zombie Milestone {pct}%"] = LocData(KILL_BASE + i, "Project Zomboid")

    cps = 10 if world.options.XPProgression.value == 2 else world.options.ChecksPerSkills.value
    for si, skill in enumerate(SKILLS):
        for lvl in range(1, cps + 1):
            table[f"Skill: {skill} Level {lvl}"] = LocData(SKILL_BASE + si*1000 + lvl, "Project Zomboid")

    if world.options.EnableBookLocations.value == 1:
        for si, skill in enumerate(SKILLS):
            if skill not in BOOK_SKILLS: continue
            for vol in range(1, BOOK_VOLUMES + 1):
                table[f"Book: {skill} Vol.{vol}"] = LocData(BOOK_BASE + si*10 + vol, "Project Zomboid")

    if world.options.EnableMagazineLocations.value == 1:
        for mi, mag in enumerate(RECIPE_MAGAZINES):
            table[f"Magazine: {mag}"] = LocData(MAG_BASE + mi, "Project Zomboid")

    for i in range(1, world.options.MediaMilestoneCount.value + 1):
        table[f"Media: {i}"] = LocData(MEDIA_BASE + i, "Project Zomboid")

    return table


def get_location_names(world: "ProjectZomboidWorld" = None) -> Dict[str, int]:
    temp: Dict[str, LocData] = {}
    for i in range(1, 101):
        temp[f"Zombie Milestone {i}%"] = LocData(KILL_BASE + i, "Project Zomboid")
    for si, skill in enumerate(SKILLS):
        for lvl in range(1, 101):
            temp[f"Skill: {skill} Level {lvl}"] = LocData(SKILL_BASE + si*1000 + lvl, "Project Zomboid")
        if skill in BOOK_SKILLS:
            for vol in range(1, BOOK_VOLUMES + 1):
                temp[f"Book: {skill} Vol.{vol}"] = LocData(BOOK_BASE + si*10 + vol, "Project Zomboid")
    for mi, mag in enumerate(RECIPE_MAGAZINES):
        temp[f"Magazine: {mag}"] = LocData(MAG_BASE + mi, "Project Zomboid")
    for i in range(1, MEDIA_MAX + 1):
        temp[f"Media: {i}"] = LocData(MEDIA_BASE + i, "Project Zomboid")
    return {name: data.ap_code for name, data in temp.items()}


def get_total_locations(world: "ProjectZomboidWorld") -> int:
    return len(get_location_table(world))
