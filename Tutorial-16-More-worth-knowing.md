# 16. More worth knowing

Smaller features and settings the earlier chapters don't need, gathered here so you know they
exist. Everything lives under **Configure Settings → Star Wars FFG** unless stated otherwise.

## Running a different game, or a translated one

- **Ruleset Settings → Configure Ruleset**: **Choose Ruleset** switches the dice and symbols
  between Star Wars and **Genesys**, plus the vehicle range system, the skill theme and whether the
  Force die appears in the roller.
- **Parry & Reflect → Configure Parry & Reflect**: the Vanilla or reSpecialized rules for Parry and
  Reflect in Apply Damage, and which talent names count as them (see
  [chapter 12](Tutorial-12-Apply-Damage-and-Apply-Crit)).
- **Localization Settings → Configure Localization**: rename **Credits**, **Obligation**, **Duty**,
  **Morality** and **Conflict** to whatever your game calls them, and sort skills by their
  translated names.
- **Skill List Import**: import a JSON skill list, which then feeds the skill theme and every new
  actor. This is the supported way to add or replace skills.

## More content

- **Adversaries Dataset Importer**, next to the OggDude importer in the Compendium sidebar footer,
  imports an SWA adversary set: a quick NPC library. See [chapter 1](Tutorial-01-Setting-up-content-for-character-creation).

## Rolling without a sheet

- The **d20 button in the chat controls** opens an empty dice pool for an ad-hoc roll.
- **Drag a weapon or a skill onto the hotbar** to make a macro that rolls it.
- **Enable Roll Audio** and its playlist setting let rolls play a sound.

## Items and gear

- **Item modifiers and attachments.** Item sheets can add modifiers, install attachments, set ranks
  and switch individual modifiers on or off; the cog opens a modifier in its own window. Vehicle
  attachments count against hard points. This is the homebrew layer under
  [chapter 6](Tutorial-06-Edit-Mode-and-Active-Effects)'s Active Effects.
- **Optional buffs.** Weapons, armour, gear, talents and attachments have an **Optional buffs**
  block under their Modifiers, on both sheet styles. Click its **+** (1), name the buff (2), such
  as "Hutt Cartel contacts", and add rows with the buff's own **+** (3): the same kinds as
  modifiers, such as skill boosts and setbacks, extra ranks, added symbols and dice upgrades. A
  buff does nothing until the player ticks it in the dice dialog
  ([chapter 9](Tutorial-09-Changing-a-roll-before-and-after)).
  - Armour offers its buffs only while equipped; weapons and gear while carried; talents always.
  - Rows count once per item in a stack and once per talent rank. A weapon's own attack rows count
    once, on attacks with that weapon.
  - A talent dropped into a specialization tree, or an attachment installed on a weapon, keeps the
    buffs it had at that moment, as it does its modifiers.

  ![The Optional buffs block on a classic item sheet](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/16-01-optional-buffs-classic.webp)

  ![The Optional buffs block on a Codex II item sheet](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/16-02-optional-buffs-codex.webp)
- **Carried.** Weapon, armour and gear rows have a suitcase toggle (1) on both sheet styles. Untick
  it for things left on the ship or at base: they stop counting toward encumbrance and offer no
  optional buffs. A greyed suitcase means not carried.

  ![The carried toggle on the classic sheet's gear list](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/16-03-carried-toggle.webp)
- **Damaged items.** An item's damage condition adds setback to rolls with it, and a badly damaged
  one refuses to roll at all.
- **Sheet Options** hold more per-document toggles than the chapters mention: Enable Force Pool,
  Enable Strain Threshold, Enable Critical Injuries, Enable Auto Soak Calculation and a per-actor
  healing item name; vehicles add Enable Hyperdrive, Enable Sensors and their defence zone layout;
  items add Enable Price and Enable Rarity.

## Look and feel

- **UI Settings → Configure UI**: the UI theme, a replacement paused icon, and the six colours for
  token wound and strain bars. It also holds **Dice Simulation Mode** and **Dice Simulation
  Count**, which drive the "Success chance" figure in the roll dialog
  ([chapter 9](Tutorial-09-Changing-a-roll-before-and-after)).
- **Show Minion Count** and **Show Adversary Count** put group size and Adversary ranks on tokens.
- **Prepend Adjective to rival tokens** gives unlinked rival tokens a random adjective, so three
  bounty hunters aren't all called the same thing.

## Writing prep notes

- **Dice glyphs in text.** Typing `:advantage:`, `:average:` or `[AB]` in a journal entry or chat
  message renders the symbol or dice. Handy for writing encounters.
- **The pop-out editor**, the expand button on any description field, is where those glyphs are
  easiest to insert.

## Other bits

- **Tour Management** (Foundry's own Game Settings) has two guided tours: **Actor Guide** and
  **Edit Mode**. Both use the Default sheet.
- **Homestead actors** are a separate actor type with Description, Upgrades and Item Storage tabs,
  on the Default sheet only.
- **Show GM Characters in Group Manager** adds GM-owned characters to the party list
  ([chapter 4](Tutorial-04-Group-Manager-Destiny-and-granting-XP)).
- **Enable Old World Compatability** helps worlds carried over from much older system versions.
- **Repair commands.** If content imported from a pack has broken effects or duplicated talents, a
  GM can run these in the browser console (F12), starting with a dry run:
  `game.starwarsffg.repairModifierEffects({dryRun: true})`, plus `repairCareerSkillEffects`,
  `repairDuplicateTalents` and `reconcileModifierEffects`.

Back to the [contents](Tutorial).
