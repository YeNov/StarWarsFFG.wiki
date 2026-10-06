# 5b. Setting up Adversary rank on a vehicle

*For the GM. Do this once for each ship that should be hard to hit.*

An ace's starfighter or a capital ship can carry the **Adversary** talent, just as an NPC does. Each
rank upgrades the difficulty of every combat check made against the ship: one purple difficulty die
becomes a red challenge die. Players don't have to do anything. When they **target** the ship, their
roll dialog shows the **Adversary Pool** switch ([chapter 8](Tutorial-08-Rolling-against-adversaries)).

A vehicle has no talents of its own, so Adversary is the **only** talent it accepts. It carries a
rank and nothing else.

## What you need

A talent item named **Adversary**, set to **Ranked**.

- If your OggDude import put one in the **Talents** compendium
  ([chapter 1](Tutorial-01-Setting-up-content-for-character-creation)), use that one: search the
  compendium for *Adversary*.
- Otherwise make your own. In the **Items** sidebar click **Create Item**, choose the type
  **Talent**, name it exactly `Adversary`, open it and tick **Ranked?**.

The name has to match the **Adversary Item Name** setting, letter for letter (it is `Adversary`
unless you changed it; see the end of this page). The vehicle checks it when you drop the talent, and
the roll dialog and the token badge check it again to decide whether it counts.

## Step 1: drop the talent on the ship

1. Make sure **Edit Mode** is off on the vehicle. While it is on, nothing can be dropped onto the
   sheet and you get *Can't do this while EditMode is enabled* ([chapter 6](Tutorial-06-Edit-Mode-and-Active-Effects)).
2. Open the vehicle's sheet.
3. Drag the **Adversary** talent from the compendium or the Items sidebar onto the sheet.

A vehicle refuses everything else that belongs to a character. Drop any other talent and a warning
says *Adversary is the only talent a vehicle can hold*; careers, specializations, Force powers and
the like are refused too.

## Step 2: set the rank

The talent arrives at whatever rank its source copy has. Set the real one on the vehicle's
**Biography** tab, called **Bio** on the Codex II sheet:

- **Default sheet.** Once the talent is aboard, the tab shows a **Talents** list above the biography
  text: the talent's name, its **Rank**, and **edit** and **delete** buttons.
- **Codex II sheet.** Under **Rarity** and **Cost** there is a row with the talent's name and rank,
  with the same two buttons at its right.

Then:

1. Click the **edit** button on the Adversary row. The talent's own sheet opens.
2. Check that **Ranked?** is ticked. The **Rank** box only appears when it is.
3. Type the number of ranks and close the window. The row on the vehicle shows the new rank straight
   away.

![The Adversary talent's sheet, ranked 3](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/15-03-adversary-talent.webp)

A rank of **0** greys the row out: the ship stays tagged but nothing gets upgraded. Click **delete**
to take the talent off the ship altogether.

If a vehicle ever ends up with two Adversary items, their ranks add together. Keep one and edit its
rank.

## Step 3: check it

- **The token.** With **Show Adversary Count** on, a token for the ship shows its rank as a badge
  once the rank is 1 or more. The badge appears, changes and disappears as you edit the rank or
  delete the talent.
- **The roll.** Target the ship (hover over its token and press **T**), then start any combat roll.
  The dialog shows **Base Pool** | **Adversary Pool (×N)**, with N the rank, and defaults to
  Adversary Pool. The **defence zone** card beside the dialog
  ([chapter 11](Tutorial-11-Vehicles-crew-and-rolling)) still appears too.

## GM settings

Under **Configure Settings → Star Wars FFG → Actor Settings → Configure Actors**:

- **Adversary Item Name** (`Adversary`): the talent name that counts. Change it if your talent has
  another name, for example in a translated compendium, and do it **before** you drop the talent. A
  talent left on a ship under the old name still shows in its list, so you can delete it, but it no
  longer counts.
- **Enable Adversary Calculation** (on): turn it off and the switch disappears from every roll,
  vehicles included.
- **Show Adversary Count** (on): the rank badge on tokens.

Next: [Edit Mode and Active Effects](Tutorial-06-Edit-Mode-and-Active-Effects)
