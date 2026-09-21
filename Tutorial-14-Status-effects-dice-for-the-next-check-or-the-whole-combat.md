# 14. Status effects: dice for the next check or the whole combat

*For the GM and players.*

A lot of results in this game are "add a boost die to your next check" or "upgrade the difficulty
of the next check": spending advantage, talents, a Despair. The token status effects handle these,
so nobody has to remember them.

## Applying one

1. Right-click the token of the character who **makes** the check, not the one it's made against.
2. Open the status effects palette on the token HUD.
3. Click the effect. It appears on the token.

![The token HUD status palette with the dice statuses](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/14-01-status-palette.webp)

## The effects

**Next Check.** Added to that character's next check, then removed automatically when they roll:

- Boost, Setback, Upgrade, Upgrade Difficulty, Difficulty
- Success, Advantage, Failure, Threat

**This Combat.** The same nine, added to every check that character makes until the combat ends.
They're removed when the combat is ended or deleted, or the character leaves the combat tracker.

**Conditions:**

- **Heavy Cover**: +2 melee and ranged defence.
- **Disoriented**: a setback die on every check until you remove it.
- **Staggered**, **Immobilized**, **Defeated**: markers only. They remind the table but don't
  change any dice.

The dice are already in the pool when the character's dice dialog opens. On the sheet's effects
list, each one is labelled **Next Check** or **Current Combat**.

![A roll dialog with a boost die added by a status](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/14-02-status-in-pool.webp)

### Things to know

- **They don't stack.** Each effect adds one die, and clicking it again on the HUD removes it.
  For more, see below.
- **Put it on the right token.** A setback for the enemy's next attack goes on the enemy, not on
  the player who earned it.

## More than one die, or more than one check

"2 boost dice on each of the next 3 checks" is beyond the core statuses. The
[**SWFFG Dice Stacks**](https://github.com/YeNov/swffg-dice-stacks) module adds it:

- **Click** a status icon again to make it last for more checks. The counter on the icon counts
  them down.
- **Shift+click** to add another die to each of those checks, shown as **×2**, **×3**…
- **Shift+right-click** removes a die; **right-click** removes a check.

It needs the [Status Icon Counters](https://gitlab.com/woodentavern/status-icon-counters) module
(`statuscounter`) with its **Rebind mouse buttons** setting turned on.

## GM: your own status effects

Add custom statuses under **Configure Settings → Star Wars FFG → Combat Settings → Configure
Combat → Custom Status Effects**. The world reloads when you save.

Next: [NPCs: minions, rivals, nemeses and adversaries](Tutorial-15-NPCs-minions-rivals-nemeses-and-adversaries)
