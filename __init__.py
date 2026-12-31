from BaseClasses import MultiWorld, Item, Tutorial, Region, Location
from worlds.AutoWorld import World, CollectionState, WebWorld
from typing import Dict

from .Locations import get_location_names, get_location_table
from .Items import create_item, create_itempool, item_table, EXTREME_ITEMS, FILLERS
from .Options import ProjectZomboidOptions, EnableBookLocations, EnableMagazineLocations, DeathLink
from .Regions import create_regions
from .Rules import set_rules

class ProjectZomboidWeb(WebWorld):
    theme = "partyTime"
    tutorials = [Tutorial(
        "Project Zomboid Setup Guide",
        "A guide to setting up Project Zomboid for Archipelago.",
        "English",
        "setup_en.md",
        "setup/en",
        ["Player"]
    )]

class ProjectZomboidWorld(World):
    game = "Project Zomboid"
    item_name_to_id = {name: data.ap_code for name, data in item_table.items() if data.ap_code is not None}
    location_name_to_id = get_location_names()
    options_dataclass = ProjectZomboidOptions
    web = ProjectZomboidWeb()
    required_client_version = (0, 6, 5)

    def __init__(self, multiworld: "MultiWorld", player: int):
        super().__init__(multiworld, player)

    def generate_early(self):
        if not self.options.EnableKillGoal.value and not self.options.EnableSkillGoal.value:
            raise Exception("Both EnableKillGoal and EnableSkillGoal are set to false, Fix this to be able to make your archipelago game.")

        if self.options.ExtremeMode.value:
            for name in EXTREME_ITEMS:
                self.multiworld.early_items[self.player][name] = 1


    def create_items(self):
        if self.options.ExtremeMode.value and self.multiworld.players > 1:
            room = sum(1 for loc in self.multiworld.get_locations()
                       if loc.player != self.player and loc.address is not None and loc.item is None)
            if room >= 5 * len(EXTREME_ITEMS):
                self.options.non_local_items.value |= set(EXTREME_ITEMS) - self.options.local_items.value
        self.multiworld.itempool += create_itempool(self)

    def create_item(self, name: str) -> Item:
        return create_item(self, name)

    def get_filler_item_name(self) -> str:
        return self.random.choice(FILLERS)

    def create_regions(self):
        create_regions(self)

    def set_rules(self):
        set_rules(self)

    def fill_slot_data(self) -> Dict[str, object]:
        return {
            "enable_kill_goal": self.options.EnableKillGoal.value,
            "enable_skill_goal": self.options.EnableSkillGoal.value,
            "enable_book_locations": self.options.EnableBookLocations.value,
            "enable_magazine_locations": self.options.EnableMagazineLocations.value,
            "death_link": self.options.DeathLink.value,
            "kill_goal": self.options.KillsRequired.value,
            "milestone_interval": self.options.MilestoneInterval.value,
            "required_completed_skills": self.options.RequiredCompletedSkills.value,
            "xp_progression": self.options.XPProgression.value,
            "max_xp_required": self.options.MaxXPRequired.value,
            "checks_per_skill": self.options.ChecksPerSkills.value,
            "maxfoodrandom": self.options.MaxFoodRandom.value,
            "maxclothrandom": self.options.MaxClothRandom.value,
            "maxmedicrandom": self.options.MaxMedicRandom.value,
            "maxweaponrandom": self.options.MaxWeaponRandom.value,
            "maxliteraturerandom": self.options.MaxLiteratureRandom.value,
            "maxcontainerrandom": self.options.MaxContainerRandom.value,
            "maxdrainablerandom": self.options.MaxDrainableRandom.value,
            "maxkeyrandom": self.options.MaxKeyRandom.value,
            "maxnormalrandom": self.options.MaxNormalRandom.value,
            "maxradiorandom": self.options.MaxRadioRandom.value,
            "maxalarmclockrandom": self.options.MaxAlarmclockRandom.value,
            "maxmoveablerandom": self.options.MaxMoveableRandom.value,
            "maxweaponpartrandom": self.options.MaxWeaponpartRandom.value,
            "maxmaprandom": self.options.MaxMapRandom.value,
            "maxalarmclockclothingrandom": self.options.MaxAlarmClockClothingRandom.value,
            "maxammorandom": self.options.MaxAmmoRandom.value,
            "maxtoolrandom": self.options.MaxToolRandom.value,
            "maxexplosivesrandom": self.options.MaxExplosivesRandom.value,
            "maxmaterialrandom": self.options.MaxMaterialRandom.value,
            "maxcarpartrandom": self.options.MaxCarPartRandom.value,
            "maxgardeningrandom": self.options.MaxGardeningRandom.value,
            "maxbagrandom": self.options.MaxBagRandom.value,
            "maxelectronicsrandom": self.options.MaxElectronicsRandom.value,
            "utility_mode": self.options.UtilityMode.value,
            "water_restore_days": self.options.WaterRestoreDays.value,
            "elec_restore_days": self.options.ElecRestoreDays.value,
            "water_outage_days": self.options.WaterOutageDays.value,
            "elec_outage_days": self.options.ElecOutageDays.value,
            "starter_recipes": self.options.StarterRecipes.value,
            "evolved_recipes": 1,
            "extreme_mode": self.options.ExtremeMode.value,
            "xp_multipliers": [
                self.options.XPMultiplierTier1.value,
                self.options.XPMultiplierTier2.value,
                self.options.XPMultiplierTier3.value,
                self.options.XPMultiplierTier4.value,
                self.options.XPMultiplierTier5.value,
            ],
            "media_milestone_count": self.options.MediaMilestoneCount.value,
            "Seed": self.multiworld.seed_name,
            "Slot": self.multiworld.player_name[self.player]
        }

    def collect(self, state: "CollectionState", item: "Item") -> bool:
        return super().collect(state, item)

    def remove(self, state: "CollectionState", item: "Item") -> bool:
        return super().remove(state, item)
