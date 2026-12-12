# 13. Healing: stimpacks and repair patches

*For players and the GM.*

Two kinds of healing item work with one click from the sheet:

| Type | Heals | For |
|---|---|---|
| **Stimpack** | 5 wounds on the first use of the day, then 4, 3, 2, 1, then nothing | living characters |
| **Emergency Repair Patch** | 3 wounds, every time | droids |

A **medpac** is ordinary gear: it gives you what you need for a Medicine check, and you roll the
check yourself. It isn't a one-click item.

## GM: making a healing item

1. Open the gear item (a Stimpack, say) and click **Sheet Options** in its title bar.
   An item in a locked compendium has no Sheet Options button: right-click the compendium and
   choose **Unlock** first.
2. Set **Medical Item Type** to **Stimpack** or **Emergency Repair Patch**.
3. Save.

Set this **before** handing the item out. The type is stored on the item itself, so copies a
character is already carrying keep whatever they were made with: fixing the compendium or world
item doesn't reach them, and each one has to be set on the character's own sheet or replaced.
Items imported from OggDude start with the type set to **No**.

![The item's Sheet Options with Medical Item Type](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/13-01-medical-item-type.webp)

## Using one

On the character's sheet, find the item in the gear list and **click its icon**. The wounds are
healed straight away, and chat says "Uses Stimpacks #2".

![The gear list with a stimpack's clickable icon](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/13-02-use-stimpack.webp)

## The uses counter

The sheet has a small **Stimpacks N/5** box next to wounds. It counts the uses so far and sets how
much the next stimpack heals.

- **− / +** change the count by hand.
- The **reset** button beside the counter (on Codex, the bed icon on the Wounds panel) asks what
  you want to do:
  - **Rest**: a night's sleep. Uses go to 0, strain is cleared, and 1 wound heals.
  - **Reset Only**: uses go to 0 and nothing else changes.

![The N/5 box and the reset prompt](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/13-03-uses-counter.webp)

### Things to know

- **Nothing resets the counter automatically.** Reset it when the characters rest.
- **One counter for both types.** A repair patch counts as a use too, so it lowers the next
  stimpack's healing.
- **Droid or living is up to you.** The system doesn't check whether a character is a droid. Use
  the right item.
- **Running out.** With **Consume Healing Item on Usage** on, each use takes one from the item's
  quantity, and you can't use it at 0.

## GM settings

Under **Configure Settings → Star Wars FFG → Actor Settings → Configure Actors**:

- **Healing Item Name** ("Stimpacks"): the default name offered in each character's Sheet
  Options. The counter and chat use the name saved on that character, so changing this setting
  doesn't rename anything until you open a character's Sheet Options and accept.
- **Consume Healing Item on Usage** (off).
- **Healing Item Action** (Prompt): what the reset button does. **Prompt** asks every time; or
  set it to always **Rest** or always **Reset Only**.

## Recovering from a critical injury

*Codex sheets only. On the Default sheet, injuries are removed by hand.*

A critical injury sticks until someone treats it, and the rules allow one attempt of each kind per
week. The **Crits** tab tracks that against the campaign day the GM advances on the Destiny Tracker
([chapter 4](Tutorial-04-Group-Manager-Destiny-and-granting-XP)).

Each injury card carries two recovery paths, and each shows either a button or a countdown:

- **Roll Resilience** — the character shrugs it off themselves: a Resilience check with one
  difficulty die per point of the injury's severity. On a net success the injury is removed. Only
  the character's owner and the GM see this button.
- **Medicine Failed** — records that someone's Medicine check to treat it failed this week, so that
  attempt is used up. Vehicles have **Failed** for a Mechanics attempt instead.

Once a path has been used this week the button becomes a labelled pip track counting the days left,
hovering to show **Self-heal in N days**, **Medicine in N days** or **Mechanics in N days**. It
clears as the GM advances the campaign day, and the card keeps the same size either way.

![An injury card with Roll Resilience and a cooldown](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/13-04-crit-recovery.webp)

The GM can turn the weekly limit on for vehicles with **Vehicle Crit Weekly Limit (House Rule)**
under **Configure Settings → Star Wars FFG → Codex Settings → Configure Codex**; it is off by
default.

Next: [Status effects](Tutorial-14-Status-effects-dice-for-the-next-check-or-the-whole-combat)
