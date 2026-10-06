# 15. NPCs: minions, rivals, nemeses and adversaries

*For the GM.*

Opposition comes in three strengths, and the system has a sheet for each.

| Type | Actor type | Tracks | Use for |
|---|---|---|---|
| **Minion** | `minion` | wounds only, pooled across the group | stormtroopers, pirates, anyone who fights as a group |
| **Rival** | `rival` | wounds only, no strain | a named thug, a bounty hunter, the local officer |
| **Nemesis** | `nemesis` | wounds and strain, takes criticals | the villain of the campaign |

Pick the type when you create the actor; they are separate types, not a character with a different
sheet. A **character** actor is a PC.

## The Adversary Sheet

There is also an **Adversary Sheet** for `character` actors, for running a full character as
opposition without the player-facing parts. Right-click the actor in the sidebar → **Configure
Sheet** and choose **Adversary Sheet**, or **Codex II Adversary Sheet** with Codex. For ordinary
opposition, the `rival` and `nemesis` types above are the simpler route.

![A rival's sheet](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/15-01-rival-sheet.webp)

## Minion groups

A minion actor is a **group**, not one body.

- **Quantity** is how many are in the group, shown as **Total** and **Alive**. The Codex sheet
  calls it **Group Strength**.
- **Wounds are one pool.** Damage goes into it, and each time it passes another **Unit Wounds**
  worth of damage, one minion drops. [Chapter 12](Tutorial-12-Apply-Damage-and-Apply-Crit) covers applying that
  damage; a critical simply kills one.
- **Group skills** are the trick worth knowing: tick a skill in the sheet's **GS** column and the group
  rolls it at **one die per minion beyond the first**, up to five. Untick it and the group has no
  training in it at all. That is how the book's minions work: four stormtroopers shoot better than
  two.
- **Kill** removes members: one minion, or the whole **Group** at once. Codex calls the second
  one **Wipe Out**.

Turn on **Show Minion Count** (**Configure Settings → Star Wars FFG → Actor Settings → Configure
Actors**) and every minion token shows *alive / total*, so you can see a group thinning out.

![A minion group's sheet: Quantity, Unit Wounds, Kill, and the GS column of group skills](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/15-02-minion-sheet.webp)

## Adversary ranks

The **Adversary** talent is what makes a foe genuinely dangerous: each rank upgrades the difficulty
of every combat check made against them. Add the talent to the NPC like any other, and set its
ranks.

- Players see the effect as the **Adversary Pool** switch in their dice dialog
  ([chapter 8](Tutorial-08-Rolling-against-adversaries)).
- **Show Adversary Count** draws the rank on the token.
- Vehicles can carry the talent too, so an ace's fighter or a capital ship is harder to hit. Drop
  it on the vehicle's sheet and set the rank on its Biography tab
  ([how](Tutorial-05b-Setting-up-Adversary-rank-on-a-vehicle)).

![The Adversary talent with ranks on an NPC or ship](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/15-03-adversary-talent.webp)

## Squadrons: minion vehicles

The same idea applies to ships. Tick **Minion Vehicle** in a vehicle's Sheet Options and it becomes
a squadron sharing one hull pool, losing a ship at a time. Crew it with minion actors so their group
skills scale with the squadron. [Chapter 11](Tutorial-11-Vehicles-crew-and-rolling#gm-minion-vehicle-groups) has the
details.

![A squadron sheet: Hull Trauma per vehicle, Vehicles In Group, Group Hull Threshold and Destroy](https://raw.githubusercontent.com/wiki/YeNov/StarWarsFFG/images/15-04-minion-vehicle.webp)

### A note on rival tokens

**Prepend Adjective to rival tokens** (Actor Settings) gives each unlinked rival token a random
adjective, so three copies of the same bounty hunter arrive with distinguishable names.

Next: [More worth knowing](Tutorial-16-More-worth-knowing)
