# 9. Changing a roll, before and after

*For players and the GM.*

A check rarely comes out of the sheet exactly right: a talent adds a boost, the GM raises the
difficulty, someone remembers a Destiny point after the dice have landed. You can edit the pool
before you roll, and the roll itself afterwards.

## Before the roll: the dice dialog

The dialog that opens from a skill or weapon shows the pool the system built, a preview of the dice
and a **Success chance** estimate that updates as you change things.

- **Add a die:** left-click its row in the dice table. **Right-click** removes one. The hint in the
  dialog says the same: *"Left click to increase dice, right click to decrease."*
- **Upgrade Ability** turns a green ability die into a yellow proficiency die; **Upgrade
  Difficulty** turns a purple difficulty die into a red challenge die. **Downgrade Ability** and
  **Downgrade Difficulty** do the reverse.
- **Fixed Results** (the collapsed section) adds guaranteed symbols to the result: click **Success**,
  **Advantage**, **Triumph** and so on to add one each, without rolling for them. Useful for a
  talent that simply grants a symbol.
- **Optional buffs** lists the situational bonuses on the character's weapons, armour, gear,
  talents and attachments that fit this roll, all unticked (they are set up on the item; see
  [chapter 16](Tutorial-16-More-worth-knowing#items-and-gear)). Tick one when it applies, say a
  "Hutt Cartel contacts" buff on a Charm check: the preview and the success chance update, and
  unticking puts the pool back as it was. The chat card names the buffs used. A Force power roll
  offers none.
- **Options** holds flavour text, a sound, and — for the GM — a share button that sends this pool
  to one player or to everyone. They each get a chat card with **"Click here to roll the dice
  pool."** Everyone rolls the same pool the GM built; it is not rebuilt from their own skills.
  Optional buffs the GM ticked arrive ticked and locked; the player can still tick the
  character's other buffs.
- If the target has the Adversary talent, the pool switch sits at the top; see
  [chapter 8](Tutorial-08-Rolling-against-adversaries).

Changes you make by hand stay yours: they survive switching between the base and adversary pools.

![The dice dialog with the dice table, upgrade buttons and Fixed Results open](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/09-01-roll-dialog-edit.webp)

![The dice dialog's Optional buffs, with Hutt Cartel contacts ticked and its boost die in the preview](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/09-06-optional-buffs-dialog.webp)

## After the roll: editing the posted result

Once the card is in chat, the dice on it can still be changed. **Right-click** a die on the card to
get its menu:

- **Reroll die** — pick a die type and roll it again in place.
- **Turn to adjacent face** — for the Unmatched Fortune signature ability. The window shows the
  face the die rolled, already selected and marked *Current*, then every face that shares an edge
  with it on the real die. Click one and **Confirm** to turn the die to it. Not offered on Force
  dice, which the ability can't turn.
- **Add a die** — roll extra dice into the result. Pick the type and how many.
- **Add result** — add symbols directly (a success, an advantage, a Triumph) without rolling
  anything. Click a symbol to add one, right-click it to subtract one. The symbols go on the roll,
  not on the die you clicked.
- **Remove die** — takes that die and its symbols out, after a confirmation.

**Right-click the card itself** (not a die) and Foundry's own message menu offers **Add result**
and **Add a die** as well.

Every edit recalculates the whole roll: successes, advantages, the net result, and whether the check
passed. The card then carries a **✎ Modified** badge so nobody mistakes an edited roll for a fresh
one.

![Right-click menu on a die in a posted roll](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/09-02-die-context-menu.webp)
![The Turn to adjacent face window: the rolled face, marked Current, then every face that shares an edge with it](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/09-05-turn-adjacent-face.webp)
![The die picker (Add a die); the Add a result picker looks the same with symbols](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/09-03-add-die.webp)
![A card showing the ✎ Modified badge](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/09-04-modified-badge.webp)

### Things to know

- **Who can edit:** the person who made the roll, and the GM. Nobody else gets the menus.
- **A GM has to be connected** when a player's edit needs writing to someone else's message;
  otherwise it says "No active GM is connected to apply this change."
- **Rerolled and added dice are really rolled**, so Dice So Nice animates them like any other roll.
- **Turning a die rolls nothing and spends nothing.** Flip the Destiny Points the ability costs on
  the Destiny Tracker as usual. Its neighbours follow the real FFG dice, so they can differ from the
  faces you see around it on the 3D die.
- **"This roll changed; please try again"** means someone else edited the same card first. Reopen
  the menu and redo your change.
- **Editing doesn't rewind Apply Damage.** If you already applied damage or a crit from a card and
  then edit the roll, fix the target's wounds by hand.

Next: [Initiative and the combat tracker](Tutorial-10-Initiative-and-the-combat-tracker)
