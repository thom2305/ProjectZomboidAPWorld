# Project Zomboid

## Required Software

- Project Zomboid, Build 42
- The [ZombieBuddy](https://steamcommunity.com/sharedfiles/filedetails/?id=3619862853) mod, installed as its own instructions say
- The [Archipelago mod for Project Zomboid](https://github.com/thom2305/ProjectZomboidAPMod/releases/latest)
- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases), only needed to create your YAML file and to
  generate or host a game

## Configuring your YAML file

### What is a YAML file and why do I need one?

Your YAML file contains a set of configuration options which provide the generator with information about how it should
generate your game. Each player of a multiworld will provide their own YAML file. This setup allows each player to enjoy
an experience customized for their taste, and different players in the same multiworld can all have different options.

### Where do I get a YAML file?

You can customize your options by using the Option Creator which is built into the Archipelago Launcher.

You can always go ahead and use the yaml which is found [here](https://github.com/thom2305/ProjectZomboidAPWorld/tree/main/docs/Project%20Zomboid.yaml)

### Connect to the MultiServer

There is no separate client to start: the mod connects to the Archipelago server by itself.

1. Start Project Zomboid with ZombieBuddy and the Archipelago mod enabled

2. Start a new save and, once in game, click the Archipelago button on the left of the screen
   - Use a new save: the kills of an existing character count right away

3. Fill in the server address (for example `archipelago.gg:38281`), your slot name and the password if there is one, then
   hit Connect
   - If it fails, the window says why (wrong address, wrong slot name, wrong password...)
   - Tick "Remember login for this save" to have the address, slot name and password filled in next time you load this
     save, and "Autoconnect" to also connect by itself. The password is stored as plain text in the save's folder
     (`archipelago-login.json`)

4. Start playing!

### The Archipelago window

- **Console:** what the server says, and chat. `!help` lists the commands of the server, `/help` those of the mod
  (`/status` shows how far you are)
- **Hints:** the hints of your slot, your hint points, and a box to ask for an item

If this window cannot be used on your computer, a simpler one opens instead. It has no Hints tab: use `!hint <item>`.

### What to expect

- **Skills:** you still earn XP, but it only counts for checks. The levels come from `Progressive Skill` items
- **Recipes:** all of them are locked, also meals such as salads and soups, until their `Progressive ... Recipes` or
  `Magazine` item arrives. The `StarterRecipes` option leaves a small set open
- **Traits:** your character starts without any. A positive trait removes the negative one that is its opposite
- **Pouch:** items you receive go to your Archipelago pouch, which weighs nothing
- **Extreme mode** (off by default, not recommended): nothing can be eaten or drunk until its `Unlock` item arrives
- Only singleplayer is supported for now

### Playing while the server cannot be reached

Once a save has been connected successfully, it can go on without the server. If the connection is lost, or the server
cannot be reached when you connect, the mod goes into offline mode: your checks are recorded and sent on the next
connection. You cannot receive items meanwhile, and only `/status` and `/reconnect` work. It needs the same address and
slot name as the last successful connection.
