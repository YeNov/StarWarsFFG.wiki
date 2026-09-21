# 6. Edit Mode and Active Effects

*For everyone who edits a character sheet.*

Most numbers on a sheet are worked out for you: characteristics, wound and strain thresholds, soak,
defence, encumbrance. Talents, species, armour and gear change them through **Active Effects**. A
cybernetic arm that grants +1 Brawn has an effect that adds 1 to Brawn.

Because those numbers are worked out, you can't type into them normally. To change one by hand,
turn on **Edit Mode**.

## Turning Edit Mode on and off

1. In the sheet's title bar, click **Sheet Options** (wrench icon).
2. Tick **Enable Edit Mode** and click **Accept**.
3. Make your changes.
4. Open **Sheet Options** again, untick **Enable Edit Mode**, and click **Accept**.

![The Sheet Options window with Enable Edit Mode](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/06-01-sheet-options.webp)

## The caveat: type the base value, not the total

While Edit Mode is on, the sheet hides every effect and shows only the **base** value, the part
that isn't coming from a talent, species or item. When you turn Edit Mode off, the effects are
added back on top of whatever you typed.

So **type the base value, never the total you want to see**.

> **Example.** The sheet shows Brawn **4**. Turn Edit Mode on and it reads **1** — the other 3 come
> from this character's species and talents.
> - Want Brawn 5? Type **2**. With Edit Mode off it shows 2 + 3 = **5**.
> - Type **5** and you end up with **8**, because the effects are added on top again.

![Characteristics with Edit Mode off: Brawn reads 4](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/06-02a-edit-mode-off.webp)

![The same row with Edit Mode on: Brawn reads its base of 1](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/06-02b-edit-mode-on.webp)

The same goes for **Obligation** and **Duty**: the box holds the base, and each Obligation or Duty
entry on the sheet is added on top.

## Things to know

- **Turn it off when you're done.** Edit Mode stays on after a page reload. While it is on:
  - you see the character without any of its effects;
  - nobody can buy with XP or drop items onto that sheet. It says "Can't do this while EditMode is
    enabled".
- **Other people still see the effects.** Edit Mode only hides them for the person editing.
- **Conditions still work.** Status icons on the token keep applying while you edit.
- **Why not edit the boosted number directly?** The sheet would save the boosted number as the new
  base and the effect would add its bonus again every time, so the stat would keep creeping up. Edit
  Mode is what prevents that.

On the Default sheet, the **Edit Mode** tour walks through this on a sample character: **Game Settings
→ Tour Management → Edit Mode**.

Next: [Spending XP as you play](Tutorial-07-Spending-XP-as-you-play)
