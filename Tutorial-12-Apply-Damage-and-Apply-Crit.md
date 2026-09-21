# 12. Apply Damage and Apply Crit

*For players and the GM.*

When a weapon attack **hits**, its chat card gets two buttons: **Apply Damage** and **Apply
Crit**. They take the damage and the critical straight from the roll to the target, so nobody has
to do the soak maths by hand.

Only the player who rolled and the GM see the buttons. A miss shows **Miss!** instead — and a
missed roll can still be edited afterwards, see [chapter 9](Tutorial-09-Changing-a-roll-before-and-after).

![A weapon hit card with Apply Damage and Apply Crit](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/12-01-hit-card.webp)

## Before you roll: target

Both buttons act on your **target**: hover over the enemy and press **T**. Target before you roll.
The dice dialog uses the target too, for [Adversary](Tutorial-08-Rolling-against-adversaries) and defence. Only the
first target is used.

## Apply Damage

1. Click **Apply Damage**.
2. Check the numbers. Both are filled in and you can change them:
   - **Damage**: the weapon's damage plus the roll's successes.
   - **Pierce**: the weapon's Pierce, plus 10 per rank of Breach.
3. Choose where it goes: **wounds** or **strain** for a character or nemesis, **hull trauma** or
   **system strain** for a vehicle. Minions and rivals always take wounds.
4. Click **Apply**.

The target's soak (armour, for a vehicle) is reduced by Pierce, and the rest of the damage is
applied.

![The Apply Damage dialog](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/12-02-apply-damage.webp)

**What people see:** everyone gets a short line, "Stormtrooper takes 10 wounds from Blaster
Rifle". That number is the damage **before** soak, so nobody can work the enemy's soak out from
it; the sheet gets the smaller number after soak. Only the GM gets the breakdown with both.

### Things to know

- **Hitting an enemy you don't own needs a GM online.** Your click is passed to the GM's Foundry to
  apply. With no GM connected you get "No GM is connected…".
- **Minion groups** take damage into their shared pool, and members drop as it fills.
- **Beskar and Cortosis armour** stop Pierce and Breach entirely, including from an armour
  attachment. The GM's breakdown says so.

## Apply Crit

The button is greyed out unless the weapon has a **Crit rating above 0** and the roll earned a
critical: advantages at least equal to that rating, or a Triumph. A weapon with no Crit rating
never enables it.

1. Click **Apply Crit**.
2. Check the **Critical Roll** dialog:
   - **Modifier**: +10 for each crit the target already has. This is filled in for you.
   - **Durable**: the target's Durable talent, subtracted automatically.
   - **Vicious**: the weapon's Vicious rating, +10 per rank. Use − / + to change it.
   - **Table**: **Critical Injuries** for characters and NPCs, **Critical Damage** for vehicles.
3. Click **Roll**.

The result is posted to chat, the injury is added to the target's sheet, and its description is
shown so everyone knows what it does.

![The Critical Roll dialog](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/12-03-apply-crit.webp)
![The injury on the target's sheet](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/12-04-crit-on-sheet.webp)

### Things to know

- **You need the tables first.** "No critical table found in this world" means the GM hasn't
  built them yet. See [chapter 3](Tutorial-03-Building-the-critical-injury-tables).
- **A crit on a minion group kills one minion** instead of rolling. On a minion vehicle group it
  destroys one ship.

## Ammo

Weapons can track a magazine, and a weapon at zero refuses to roll with **"Not enough ammo!"**
There are two modes:

- **Per weapon (default).** Tick **Enable Ammo** in the weapon's Sheet Options. The card shows a
  magazine you reload by hand.
- **From the Limited Ammo quality.** With the world setting **Use Limited Ammo Quality** on
  (**Configure Settings → Star Wars FFG → Combat Settings → Configure Combat**), the weapon's
  Limited Ammo quality provides the magazine size instead, and the per-weapon tick is disabled with
  a note saying so.

Each roll of the weapon spends one round. On the Codex sheet the ammo chip is on the expanded
weapon card with − / + buttons.

![A weapon's ammo counter](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/12-05-ammo-chip.webp)

Next: [Healing: stimpacks and repair patches](Tutorial-13-Healing-stimpacks-and-repair-patches)
