from dataclasses import dataclass
from worlds.AutoWorld import PerGameCommonOptions
from Options import Range, OptionGroup, DefaultOnToggle, Toggle, Choice, DeathLink

class EnableKillGoal(DefaultOnToggle):
    """Enable kill goal as a victory condition."""
    display_name = "Enable Kill Goal"

class EnableSkillGoal(Toggle):
    """Enable skill completion as a victory condition."""
    display_name = "Enable Skill Goal"

class KillsRequired(Range):
    """
    How many zombies you must kill to achieve victory.
    Only used if Kill Goal is enabled.
    """
    display_name = "Kills Required"
    range_start = 1
    range_end = 500000
    default = 100

class RequiredCompletedSkills(Range):
    """
    Amount of Skills to be completed to achieve victory.
    Completed skills mean reaching the amount of checks set in ChecksPerSkills.
    Only used if Skill Goal is enabled.
    """
    display_name = "Required Completed Skills"
    range_start = 1
    range_end = 35
    default = 5

class XPProgression(Choice):
    """
    If set on Linear, your checks will require the same amount of XP for each check.
    If set on Exponential, your checks will require higher and higher amounts of XP.
    If set on Vanilla, it will require the same amount as PZ default XP requirements.
    """
    display_name = "XP Progression"
    option_linear = 0
    option_exponential = 1
    option_vanilla = 2
    default = 2

class MaxXPRequired(Range):
    """
    The Total XP required for one skill.
    Default is same as vanilla: 32775
    """
    display_name = "Max XP Required"
    range_start = 1
    range_end = 2147483646
    default = 32775

class ChecksPerSkills(Range):
    """
    The amount of checks per skill.
    Default is same as vanilla: 10
    """
    display_name = "Checks Per Skills"
    range_start = 1
    range_end = 100
    default = 10

class MilestoneInterval(Range):
    """
    How often (in % of the goal) you receive a new location check.
    If set to 1, you get a check every 1%.
    If set to 5, you get a check every 5%.
    """
    display_name = "Milestone Interval"
    range_start = 1
    range_end = 100
    default = 5

class MaxFoodRandom(Range):
    """Maximum amount of food items given when receiving 'Random Food' Check."""
    display_name = "Maximum Obtainable Food"
    range_start = 1
    range_end = 100
    default = 5

class MaxClothRandom(Range):
    """Maximum amount of Clothing items given when receiving 'Random Cloth' Check."""
    display_name = "Maximum Obtainable Clothing"
    range_start = 1
    range_end = 100
    default = 5

class MaxMedicRandom(Range):
    """Maximum amount of Medical items given when receiving 'Random Medic' Check."""
    display_name = "Maximum Obtainable Medical"
    range_start = 1
    range_end = 100
    default = 5

class MaxWeaponRandom(Range):
    """Maximum amount of Weapon items given when receiving 'Random Weapon' Check."""
    display_name = "Maximum Obtainable Weapons"
    range_start = 1
    range_end = 100
    default = 5

class MaxLiteratureRandom(Range):
    """Maximum amount of Literature items given when receiving 'Random Literature' Check."""
    display_name = "Maximum Obtainable Literature"
    range_start = 1
    range_end = 100
    default = 5

class MaxContainerRandom(Range):
    """Maximum amount of Container items given when receiving 'Random Container' Check."""
    display_name = "Maximum Obtainable Containers"
    range_start = 1
    range_end = 100
    default = 5

class MaxDrainableRandom(Range):
    """Maximum amount of Drainable items given when receiving 'Random Drainable' Check."""
    display_name = "Maximum Obtainable Drainables"
    range_start = 1
    range_end = 100
    default = 5

class MaxKeyRandom(Range):
    """Maximum amount of Key items given when receiving 'Random Key' Check."""
    display_name = "Maximum Obtainable Keys"
    range_start = 1
    range_end = 100
    default = 5

class MaxNormalRandom(Range):
    """Maximum amount of Normal items given when receiving 'Random Normal' Check."""
    display_name = "Maximum Obtainable Normal Items"
    range_start = 1
    range_end = 100
    default = 5

class MaxRadioRandom(Range):
    """Maximum amount of Radio items given when receiving 'Random Radio' Check."""
    display_name = "Maximum Obtainable Radios"
    range_start = 1
    range_end = 100
    default = 5

class MaxAlarmclockRandom(Range):
    """Maximum amount of Alarmclock items given when receiving 'Random Alarmclock' Check."""
    display_name = "Maximum Obtainable Alarm Clocks"
    range_start = 1
    range_end = 100
    default = 5

class MaxMoveableRandom(Range):
    """Maximum amount of Moveable items given when receiving 'Random Moveable' Check."""
    display_name = "Maximum Obtainable Moveables"
    range_start = 1
    range_end = 100
    default = 5

class MaxWeaponpartRandom(Range):
    """Maximum amount of Weaponpart items given when receiving 'Random Weaponpart' Check."""
    display_name = "Maximum Obtainable Weapon Parts"
    range_start = 1
    range_end = 100
    default = 5

class MaxMapRandom(Range):
    """Maximum amount of Map items given when receiving 'Random Map' Check."""
    display_name = "Maximum Obtainable Maps"
    range_start = 1
    range_end = 100
    default = 5

class MaxAlarmClockClothingRandom(Range):
    """Maximum amount of AlarmClockClothing items given when receiving 'Random AlarmClockClothing' Check."""
    display_name = "Maximum Obtainable Alarm Clock Clothing"
    range_start = 1
    range_end = 100
    default = 5

class MaxAmmoRandom(Range):
    """Maximum amount of ammunition items given when receiving 'Random Ammo' Check."""
    display_name = "Maximum Obtainable Ammo"
    range_start = 1
    range_end = 100
    default = 5

class MaxToolRandom(Range):
    """Maximum amount of tool items given when receiving 'Random Tool' Check."""
    display_name = "Maximum Obtainable Tool"
    range_start = 1
    range_end = 100
    default = 5

class MaxExplosivesRandom(Range):
    """Maximum amount of explosive items given when receiving 'Random Explosives' Check."""
    display_name = "Maximum Obtainable Explosives"
    range_start = 1
    range_end = 100
    default = 5

class MaxMaterialRandom(Range):
    """Maximum amount of crafting material items given when receiving 'Random Material' Check."""
    display_name = "Maximum Obtainable Material"
    range_start = 1
    range_end = 100
    default = 5

class MaxCarPartRandom(Range):
    """Maximum amount of car part items given when receiving 'Random Car Part' Check."""
    display_name = "Maximum Obtainable Car Part"
    range_start = 1
    range_end = 100
    default = 5

class MaxGardeningRandom(Range):
    """Maximum amount of gardening items given when receiving 'Random Gardening' Check."""
    display_name = "Maximum Obtainable Gardening"
    range_start = 1
    range_end = 100
    default = 5

class MaxBagRandom(Range):
    """Maximum amount of bag items given when receiving 'Random Bag' Check."""
    display_name = "Maximum Obtainable Bag"
    range_start = 1
    range_end = 100
    default = 5

class MaxElectronicsRandom(Range):
    """Maximum amount of electronics items given when receiving 'Random Electronics' Check."""
    display_name = "Maximum Obtainable Electronics"
    range_start = 1
    range_end = 100
    default = 5

class MediaMilestoneCount(Range):
    """Number of media checks. Every different VHS tape, music CD, flier, brochure or comic you watch, listen to or
    read sends the next one, whatever its kind. 709 is everything in the game (283 tapes, 69 CDs, 133 fliers and
    brochures, 224 comics, build 42.22), 290 is recommended."""
    display_name = "Media Milestone Count"
    range_start = 1
    range_end = 709
    default = 290

class XPMultiplierTier1(Range):
    """XP multiplier given by the 1st "Progressive <Skill> Multiplier" item of a skill. Same for all skills.
    Tiers replace each other (they do not stack). With no item the multiplier is x1."""
    display_name = "XP Multiplier Tier 1"
    range_start = 1
    range_end = 100
    default = 3

class XPMultiplierTier2(Range):
    """XP multiplier given by the 2nd "Progressive <Skill> Multiplier" item of a skill."""
    display_name = "XP Multiplier Tier 2"
    range_start = 1
    range_end = 100
    default = 5

class XPMultiplierTier3(Range):
    """XP multiplier given by the 3rd "Progressive <Skill> Multiplier" item of a skill."""
    display_name = "XP Multiplier Tier 3"
    range_start = 1
    range_end = 100
    default = 8

class XPMultiplierTier4(Range):
    """XP multiplier given by the 4th "Progressive <Skill> Multiplier" item of a skill."""
    display_name = "XP Multiplier Tier 4"
    range_start = 1
    range_end = 100
    default = 12

class XPMultiplierTier5(Range):
    """XP multiplier given by the 5th "Progressive <Skill> Multiplier" item of a skill."""
    display_name = "XP Multiplier Tier 5"
    range_start = 1
    range_end = 100
    default = 16

class StarterRecipes(Toggle):
    """Every recipe starts locked and is unlocked by "Progressive <Category> Recipes" items (hard mode).
    If enabled, a small starter set stays unlocked from the beginning: opening and slicing food, unpacking
    boxes, ripping clothes, bandages, campfire and barricades."""
    display_name = "Starter Recipes"

class EnableBookLocations(DefaultOnToggle):
    """Each skill book volume (Vol.1-5) is a separate check.
    Books give no XP multiplier any more: they are only locations."""
    display_name = "Enable Book Locations"

class UtilityMode(Choice):
    """How the water and electricity items work (water and electricity always have their own items).
    permanent_restore: ONE restore item per utility turns it on for good; each outage item cuts it for some days.
    permanent_loss: several restore items give some days of service each; ONE loss item per utility cuts it
        for good (and cancels a running restore) until a restore arrives.
    all_timed: restores give some days of service, outages cut it for some days. An outage always wins:
        it cancels a running restore, and a restore received during an outage is lost."""
    display_name = "Utility Mode"
    option_permanent_restore = 0
    option_permanent_loss = 1
    option_all_timed = 2
    default = 0

class WaterRestoreDays(Range):
    """Days of water given by one Water Supply item (modes permanent_loss and all_timed). Restores stack."""
    display_name = "Water Restore Days"
    range_start = 1
    range_end = 365
    default = 3

class ElecRestoreDays(Range):
    """Days of electricity given by one Electricity item (modes permanent_loss and all_timed). Restores stack."""
    display_name = "Electricity Restore Days"
    range_start = 1
    range_end = 365
    default = 3

class WaterOutageDays(Range):
    """Days the water is cut by one Water Shutoff item (modes permanent_restore and all_timed). Outages stack."""
    display_name = "Water Outage Days"
    range_start = 1
    range_end = 365
    default = 2

class ElecOutageDays(Range):
    """Days the electricity is cut by one Power Outage item (modes permanent_restore and all_timed). Outages stack."""
    display_name = "Electricity Outage Days"
    range_start = 1
    range_end = 365
    default = 2

class WaterRestoreCount(Range):
    """Number of Water Supply items in the pool (modes permanent_loss and all_timed).
    Reduced automatically if the pool has no room for them."""
    display_name = "Water Restore Items"
    range_start = 1
    range_end = 50
    default = 6

class ElecRestoreCount(Range):
    """Number of Electricity items in the pool (modes permanent_loss and all_timed).
    Reduced automatically if the pool has no room for them."""
    display_name = "Electricity Restore Items"
    range_start = 1
    range_end = 50
    default = 6

class WaterTrapCount(Range):
    """Number of Water Shutoff items in the pool (modes permanent_restore and all_timed).
    Reduced automatically if the pool has no room for them."""
    display_name = "Water Shutoff Items"
    range_start = 1
    range_end = 50
    default = 4

class ElecTrapCount(Range):
    """Number of Power Outage items in the pool (modes permanent_restore and all_timed).
    Reduced automatically if the pool has no room for them."""
    display_name = "Power Outage Items"
    range_start = 1
    range_end = 50
    default = 4

class ExtremeMode(Toggle):
    """NOT RECOMMENDED. Everything edible and drinkable is locked, even tap and rain water, until 8 items unlock it:
    Water, Other Drinks, Canned Food, Fruit and Vegetables, Meat and Fish, Bread and Grains, Snacks and Sweets,
    Cooked Meals. Medicine is not locked. Expect to lose several characters before they arrive.
    These items come first: they are placed as early as possible, and in the other players' games if there are any."""
    display_name = "Extreme Mode"

class JunkTrapCount(Range):
    """Number of Junk items in the pool: useless light items and keys sent to your pouch.
    They only take the place of random items, so there can be fewer if the pool has no room."""
    display_name = "Junk Items"
    range_start = 0
    range_end = 100
    default = 10

class EnableMagazineLocations(DefaultOnToggle):
    """Reading a recipe magazine sends a location check.
    Its recipes come from the matching Magazine item, which can be anywhere in the multiworld."""
    display_name = "Enable Magazine Locations"

@dataclass
class ProjectZomboidOptions(PerGameCommonOptions):
    EnableKillGoal: EnableKillGoal
    EnableSkillGoal: EnableSkillGoal
    EnableBookLocations: EnableBookLocations
    EnableMagazineLocations: EnableMagazineLocations
    DeathLink: DeathLink
    KillsRequired: KillsRequired
    RequiredCompletedSkills: RequiredCompletedSkills
    MilestoneInterval: MilestoneInterval
    XPProgression: XPProgression
    MaxXPRequired: MaxXPRequired
    ChecksPerSkills: ChecksPerSkills
    StarterRecipes: StarterRecipes
    ExtremeMode: ExtremeMode
    UtilityMode: UtilityMode
    WaterRestoreDays: WaterRestoreDays
    ElecRestoreDays: ElecRestoreDays
    WaterOutageDays: WaterOutageDays
    ElecOutageDays: ElecOutageDays
    WaterRestoreCount: WaterRestoreCount
    ElecRestoreCount: ElecRestoreCount
    WaterTrapCount: WaterTrapCount
    ElecTrapCount: ElecTrapCount
    JunkTrapCount: JunkTrapCount
    XPMultiplierTier1: XPMultiplierTier1
    XPMultiplierTier2: XPMultiplierTier2
    XPMultiplierTier3: XPMultiplierTier3
    XPMultiplierTier4: XPMultiplierTier4
    XPMultiplierTier5: XPMultiplierTier5
    MaxFoodRandom: MaxFoodRandom
    MaxClothRandom: MaxClothRandom
    MaxMedicRandom: MaxMedicRandom
    MaxWeaponRandom: MaxWeaponRandom
    MaxLiteratureRandom: MaxLiteratureRandom
    MaxContainerRandom: MaxContainerRandom
    MaxDrainableRandom: MaxDrainableRandom
    MaxKeyRandom: MaxKeyRandom
    MaxNormalRandom: MaxNormalRandom
    MaxRadioRandom: MaxRadioRandom
    MaxAlarmclockRandom: MaxAlarmclockRandom
    MaxMoveableRandom: MaxMoveableRandom
    MaxWeaponpartRandom: MaxWeaponpartRandom
    MaxMapRandom: MaxMapRandom
    MaxAlarmClockClothingRandom: MaxAlarmClockClothingRandom
    MaxAmmoRandom: MaxAmmoRandom
    MaxToolRandom: MaxToolRandom
    MaxExplosivesRandom: MaxExplosivesRandom
    MaxMaterialRandom: MaxMaterialRandom
    MaxCarPartRandom: MaxCarPartRandom
    MaxGardeningRandom: MaxGardeningRandom
    MaxBagRandom: MaxBagRandom
    MaxElectronicsRandom: MaxElectronicsRandom
    MediaMilestoneCount: MediaMilestoneCount

def create_option_groups():
    return [
        OptionGroup(
            name="Goal Options",
            options=[EnableKillGoal, EnableSkillGoal, EnableBookLocations, EnableMagazineLocations, DeathLink, KillsRequired, RequiredCompletedSkills, MilestoneInterval, MediaMilestoneCount]
        ),
        OptionGroup(
            name="Skill Options",
            options=[XPProgression, MaxXPRequired, ChecksPerSkills, StarterRecipes, ExtremeMode,
                     XPMultiplierTier1, XPMultiplierTier2, XPMultiplierTier3,
                     XPMultiplierTier4, XPMultiplierTier5]
        ),
        OptionGroup(
            name="Water and Electricity",
            options=[UtilityMode, WaterRestoreDays, ElecRestoreDays, WaterOutageDays, ElecOutageDays,
                     WaterRestoreCount, ElecRestoreCount, WaterTrapCount, ElecTrapCount]
        ),
        OptionGroup(
            name="Item Pool Options",
            options=[
                MaxFoodRandom, MaxClothRandom, MaxMedicRandom, MaxWeaponRandom,
                MaxLiteratureRandom, MaxContainerRandom, MaxDrainableRandom,
                MaxKeyRandom, MaxNormalRandom, MaxRadioRandom, MaxAlarmclockRandom,
                MaxMoveableRandom, MaxWeaponpartRandom, MaxMapRandom, MaxAlarmClockClothingRandom,
                MaxAmmoRandom, MaxToolRandom, MaxExplosivesRandom, MaxMaterialRandom,
                MaxCarPartRandom, MaxGardeningRandom, MaxBagRandom, MaxElectronicsRandom,
                JunkTrapCount
            ]
        )
    ]
