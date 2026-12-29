# StarCraft Endgame for Path of Exile 2

[StarCraft-Endgame-1.0.1a.filter](StarCraft-Endgame-1.0.1a.filter) builds on
[NeverSink's](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2)
1.0.1a Uber Strict filter. The extra visibility restrictions start at **area level 80**.
Value tiers are a snapshot of the base filter. They do not track live prices.

## What stays visible at 80+

| Drop | Rule |
| --- | --- |
| Currency | Keep Exalted, Chaos, Divine and other S through C tiers. Show regular D-tier stacks of 5+ and the two D-tier crests at any size. |
| Gold and materials | Show gold at 2,000+, Verisium at 30+, and every Breach and Simulacrum splinter, including singles. |
| Equipment | Keep selected tier 4 rares, tier 5 rares and magic gear, top item-level 82+ crafting bases, and special exceptions such as extra sockets and overquality. |
| Gems | Show level 20+ uncut skill and spirit gems. Hide ordinary uncut supports. Keep lineage and special gem rules. |
| Waystones | Keep T15 quietly, highlight T16+, and preserve enchanted or seven-mod corrupted T14 exceptions. |
| Other | Keep the base unique tiers, special jewels, rare jewels, keys, quest items and unknown-item safeguards. Hide ordinary magic jewels and D-tier socketables, emotions and essences. |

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
