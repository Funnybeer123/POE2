# StarCraft Endgame for Path of Exile 2

[StarCraft-Endgame-1.0.1a.filter](StarCraft-Endgame-1.0.1a.filter) builds on
[NeverSink's](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2)
1.0.1a Uber Strict filter. The extra visibility restrictions start at **area level 80**.

## 10 Exalted minimum for guaranteed visibility

Every priced entry worth **at least 10 Exalted per item** in the December 29, 2026
Conquerors of Wraeclast softcore snapshot is visible, even as a single drop.
Cheaper drops that already showed, including both kinds of splinter, stay visible.
These are fixed rules. They do not fetch market prices during play.

The [poe.ninja data](https://poe.ninja/docs/api) covered 15 exchange categories
and 9 listing categories at 19:03 UTC, using 372.8 Exalted per Divine.
The matching rules were checked against 865 qualifying entries out of 1,540.
The 33 previously hidden entries are covered by the following exceptions.

| Item family | Added visibility |
| --- | --- |
| Materials | Gnawed Rib and Runic Alloy, including stacks of 1–4 |
| Lesser essences | Abrasion, Opulence and Ruin |
| Runes | Body, Charging, Iron, Lesser Body, Lesser Robust, Rebirth, Reach and the Hunt |
| Uncut Skill Gems | Levels 1, 7 and 19 |
| Uncut Spirit Gems | Levels 4, 7–9, 11 and 14–19 |
| Unique bases | Ancient Visor, Flanged Mace, Hardwood Spear, Knight Armour and Pyrophyte Staff |

Shared bases can reveal cheaper uniques too. For example, Knight Armour covers
both Irongrasp and Perfidy. A market listing does not guarantee a sale or a drop.
Random rolls and items without market quotes still use the underlying filter rules.

## What stays visible at 80+

| Drop | Rule |
| --- | --- |
| Currency | Keep Exalted, Chaos, Divine and other S through C tiers. Show regular D-tier stacks of 5+ except for the two crests and the materials above, which show at any size. |
| Gold and materials | Show gold at 2,000+, Verisium at 30+, and every Breach and Simulacrum splinter, including singles. |
| Equipment | Keep selected tier 4 rares, tier 5 rares and magic gear, top item-level 82+ crafting bases, and special exceptions such as extra sockets and overquality. |
| Gems | Show level 20+ uncut skill and spirit gems and the levels above. Hide ordinary uncut supports. Keep lineage and special gem rules. |
| Waystones | Keep T15 quietly, highlight T16+, and preserve enchanted or seven-mod corrupted T14 exceptions. |
| Other | Keep the base unique tiers, special jewels, rare jewels, keys, quest items and unknown-item safeguards. Hide ordinary magic jewels and D-tier socketables, emotions and essences except as listed above. |

## Voice cues

Each voiced rule uses one consistent clip and a built-in fallback via
[CustomAlertSoundOptional](https://www.pathofexile.com/item-filter/about).
The 24 StarCraft recordings are local assets and are excluded from this repository.

| Drop | Unit |
| --- | --- |
| Mirror of Kalandra | Battlecruiser |
| Divine Orb | Dark Templar |
| Exalted Orb | Marine |
| Other S-tier currency | Archon |
| A / B / C / D currency | High Templar / Zealot / Marauder / SCV |
| Pinnacle keys | Battlecruiser |
| Level 20 uncut skill or spirit gem | Archon |

## Installation

Copy the filter to the folder opened by the game's item filter settings.
Select **StarCraft-Endgame-1.0.1a** in the item filter dropdown and save.
If updating a file that is already selected, use the reload button beside it.

With Python 3.9+ and a local pack of 24 `SCR_*.mp3` files, close the game
and run these commands from this directory in PowerShell.

```powershell
$game = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games\Path of Exile 2'
python install.py "$game" --voices "C:\path\to\Pack" --select
python check_filter.py "$game"
```

The installer copies the clips as `SC101_*.mp3` and refuses to overwrite differing files.
Omit `--voices` and its path for built-in sounds only. Omit `--select` to leave settings
unchanged. When changing the selection, it backs up the original configuration.

Run `python check_filter.py` without a folder for offline rule checks.
These examples test first-match visibility and selected sounds. Confirm loading and
playback in the game client.
