"""Static checks and first-match examples for this filter. Run with Python 3."""
from pathlib import Path
import operator
import re
import sys

path = Path(__file__).with_name("StarCraft-Endgame-1.0.1a.filter")
text = path.read_text(encoding="utf-8-sig")
rules = []
sounds = set()
ops = {"": operator.eq, "==": operator.eq, ">=": operator.ge,
       "<=": operator.le, "<": operator.lt, ">": operator.gt}
for num, line in enumerate(text.splitlines(), 1):
    line = line.split("#", 1)[0].strip()
    if not line:
        continue
    if line in ("Show", "Hide"):
        conditions, actions = [], {}
        rules.append((line, conditions, actions, num))
        continue
    key, _, value = line.partition(" ")
    if key.startswith(("Set", "Play", "Minimap", "Custom", "Disable", "Continue")):
        assert key not in actions, (num, key)
        actions[key] = value
    elif key in ("BaseType", "Class"):
        names = re.findall('"([^"]+)"', value)
        assert names and value.count('"') == 2 * len(names), num
        conditions.append((key, "exact" if value.startswith("==") else "contains", names))
    elif key == "Rarity":
        conditions.append((key, "exact", value.split()))
    elif key == "HasExplicitMod":
        # Examples use matching mod counts, not the game's mod name parser.
        conditions.append((key, ">=", int(value.split()[0][2:])))
    elif value in ("True", "False"):
        conditions.append((key, "", value == "True"))
    else:
        match = re.fullmatch(r"(>=|<=|==|>|<)?\s*(\d+)", value)
        assert match, (num, line)
        conditions.append((key, match[1] or "", int(match[2])))

for mode, conditions, actions, num in rules:
    if "CustomAlertSoundOptional" in actions:
        m = re.fullmatch(r'"(SC101_[a-z]+_0[123]\.mp3)" (\d+)', actions["CustomAlertSoundOptional"])
        assert m and 0 < int(m[2]) <= 300, num
        assert "PlayAlertSound" in actions and mode == "Show" and "Continue" not in actions, num
        sounds.add(m[1])
assert len(sounds) == 24
assert rules[-1][0:2] == ("Show", [])
if len(sys.argv) == 2:
    folder = Path(sys.argv[1])
    assert (folder / path.name).read_bytes() == path.read_bytes()
    for name in sounds:
        assert (folder / name).stat().st_size > 1000, name


def matches(item, condition):
    key, op, expected = condition
    value = item.get(key, 0)
    if op == "exact":
        return value in expected
    if op == "contains":
        return any(name in value for name in expected)
    return ops[op](value, expected)


def first(item):
    for mode, conditions, actions, num in rules:
        if "Continue" not in actions and all(matches(item, c) for c in conditions):
            return mode, actions.get("CustomAlertSoundOptional", ""), num
    raise AssertionError(item)


cases = 0


def check(base, mode, cls="Stackable Currency", voice=None, **attrs):
    global cases
    item = dict(BaseType=base, Class=cls, AreaLevel=82, ItemLevel=83, Rarity="Normal",
                StackSize=1, Width=1, Height=1)
    item.update(attrs)
    decision, audio, num = first(item)
    assert decision == mode and (voice is None or voice in audio), (item, decision, audio, num)
    cases += 1


for area in (79, 80, 83):
    for name, cue in [("Mirror of Kalandra", "battlecruiser_01"), ("Divine Orb", "darktemplar_01"),
                      ("Exalted Orb", "marine_01"), ("Perfect Exalted Orb", "archon_01"),
                      ("Hinekora's Lock", "archon_01"), ("Chaos Orb", "zealot_01"),
                      ("Greater Exalted Orb", "marauder_01"), ("Fracturing Orb", "hightemplar_01")]:
        check(name, "Show", voice=cue, AreaLevel=area)
    for base, cls, attrs in [
        ("Gold", "Gold", dict(StackSize=1999)),
        ("Regal Orb", "Stackable Currency", dict(StackSize=4)),
        ("Uncut Skill Gem", "Skill Gems", dict(GemLevel=18)),
        ("Uncut Spirit Gem", "Skill Gems", dict(GemLevel=13)),
        ("Uncut Support Gem", "Support Gems", dict(GemLevel=5)),
        ("Waystone", "Waystones", dict(WaystoneTier=14)),
        ("Sapphire", "Jewels", dict(Rarity="Magic")),
        ("Vile Robe", "Body Armours", dict(Rarity="Rare", UnidentifiedItemTier=3)),
        ("Verisium", "Stackable Currency", dict(StackSize=29)),
    ]:
        check(base, "Hide" if area >= 80 else "Show", cls, AreaLevel=area, **attrs)

# Conquerors of Wraeclast, 2026-12-29. Test both sides of the former stack cutoff.
for area in (79, 80, 83):
    for cls, bases in [
        ("Stackable Currency", ["Gnawed Rib", "Runic Alloy", "Lesser Essence of Abrasion",
                                "Lesser Essence of Opulence", "Lesser Essence of Ruin"]),
        ("Augment", ["Body Rune", "Charging Rune", "Iron Rune", "Lesser Body Rune",
                     "Lesser Robust Rune", "Rebirth Rune", "Rune of Reach", "Rune of the Hunt"]),
    ]:
        for base in bases:
            for count in (1, 2, 4, 5, 20):
                check(base, "Show", cls, "scv_02", AreaLevel=area, StackSize=count)
    for kind, levels in [("Skill", [1, 7, 19]), ("Spirit", [4, 7, 8, 9, 11, 14, 15, 16, 17, 18, 19])]:
        for level in levels:
            check(f"Uncut {kind} Gem", "Show", "Skill Gems", "hightemplar_03" if area >= 80 else None,
                  AreaLevel=area, GemLevel=level)
    for base, cls in [("Ancient Visor", "Helmets"), ("Knight Armour", "Body Armours"),
                      ("Hardwood Spear", "Spears"), ("Flanged Mace", "One Hand Maces"),
                      ("Pyrophyte Staff", "Staves")]:
        check(base, "Show", cls, "zealot_02", Rarity="Unique", AreaLevel=area)
check("Knight Armour", "Hide", "Body Armours", Rarity="Normal")
check("Acrid Wand", "Hide", "Wands", Rarity="Unique")
check("Adept Rune", "Hide", "Augment")
check("Gold", "Show", "Gold", StackSize=2000)
check("Gold", "Show", "Gold", "scv_01", StackSize=5000)
check("Regal Orb", "Show", StackSize=5)
check("Medved's Crest of the Circle", "Show")
for area in (79, 80, 83):
    for name in ("Breach Splinter", "Simulacrum Splinter"):
        for count in (1, 2, 3, 4, 8, 15, 20):
            check(name, "Show", AreaLevel=area, StackSize=count)
check("Verisium", "Show", StackSize=30)
check("Uncut Spirit Gem", "Show", "Skill Gems", "archon_03", GemLevel=20)
check("Uncut Skill Gem", "Show", "Skill Gems", "archon_03", GemLevel=20)
check("Waystone", "Show", "Waystones", WaystoneTier=15)
check("Waystone", "Show", "Waystones", "marine_02", WaystoneTier=16)
check("Waystone", "Show", "Waystones", WaystoneTier=14, AnyEnchantment=True)
check("Waystone", "Show", "Waystones", WaystoneTier=14, Corrupted=True, HasExplicitMod=7)
check("Vile Robe", "Show", "Body Armours", Rarity="Rare", UnidentifiedItemTier=4)
check("Vile Robe", "Hide", "Body Armours", Rarity="Magic", UnidentifiedItemTier=4)
check("Vile Robe", "Show", "Body Armours", Rarity="Magic", UnidentifiedItemTier=5)
check("Vile Robe", "Show", "Body Armours", ItemLevel=82)
check("Vile Robe", "Hide", "Body Armours", ItemLevel=81)
check("Vile Robe", "Show", "Body Armours", Rarity="Rare", AlwaysShow=True)
check("Sapphire", "Show", "Jewels", Rarity="Rare")
check("Heavy Belt", "Show", "Belts", Rarity="Unique")
check("Unknown", "Show", "Pinnacle Keys", "battlecruiser_02")
check("Unknown", "Show", "Quest Items")
check("Unknown", "Show", "Unknown")
print(f"Passed {cases} examples across {len(rules)} rules and {len(sounds)} clips.")
