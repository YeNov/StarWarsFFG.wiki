# 10. Initiative and the combat tracker

*For players and the GM.*

FFG initiative doesn't order individuals: it produces a list of **slots**, and on each turn your
side decides who fills the next slot of its kind. The combat tracker works that way too.

## Rolling initiative

1. Put the combatants into the tracker: select the tokens and add them, or use the fist button in
   the **Group Manager** to add the whole party ([chapter 4](Tutorial-04-Group-Manager-Destiny-and-granting-XP)).
2. Roll initiative for a combatant. The dialog is titled **Rolling Initiative**, with:
   - a picker for the base skill, hinted *"Select the base skill to use for Initiative"* —
     **Vigilance** for being alert, **Cool** for being ready;
   - the usual dice controls, plus *"Add Success/Advantages to Roll"* for talents and
     circumstances that simply grant symbols.
3. Roll. Successes order the slots, and advantages break ties.

The party's default skill is set by **Initiative Mode** at the top of the Group Manager.

![The Rolling Initiative dialog with the skill picker](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/10-01-initiative-dialog.webp)

## The tracker: slots, not people

Combatants are grouped by disposition — **Friendly Actors**, **Enemy Actors**, **Neutral Actors**
and, for the GM, **Secret Disposition**. Each rolled slot appears in order, and a slot nobody has
taken yet reads **Unused … Slot**.

- **Claim Slot** on an unused slot puts your character in it. Select exactly one of your tokens
  first: the system says *"You must have exactly one token selected to claim an initiative slot"*,
  the token has to be in the combat, and its disposition has to match the slot's.
- The GM can right-click a slot for **Un-claim Initiative Slot** and **Remove Initiative Slot**.
- **Add Slot** creates one by hand: **Provide Slot Details** asks for the **Initiative value for
  Slot** and its **Disposition** (Friendly / Neutral / Enemy), then **Submit**. Useful for an NPC
  who joins mid-fight.

![The tracker with claimed and unused slots by disposition](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/10-02-tracker-slots.webp)
![The Provide Slot Details dialog](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/10-03-add-slot.webp)

## Vehicles

A vehicle rolls initiative through its **Pilot** crew member — with no pilot aboard it can't roll at
all, and nothing appears on screen to tell you. Which role is used is configurable in **Configure
Settings → Star Wars FFG → Crew Roles → Configure Crew Roles**; see
[chapter 11](Tutorial-11-Vehicles-crew-and-rolling).

## GM settings

Under **Configure Settings → Star Wars FFG → Combat Settings → Configure Combat**:

- **Use Generic Slots** — the claimable slots described above. Turn it off to get a plain named
  tracker where each combatant keeps their own initiative.
- **Initiative Rule** — the default skill used when rolling.
- **Remove Combatant Action** — what happens to a slot when you remove a combatant.

Next: [Vehicles: crew and rolling](Tutorial-11-Vehicles-crew-and-rolling)
