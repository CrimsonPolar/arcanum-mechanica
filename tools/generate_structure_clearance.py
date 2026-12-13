"""Regenerate the structure clearance overrides in kubejs/data.

Worldgen features from mods can overwrite structures such as villages: trees grow
through houses, and rocks, spikes and spires stand inside them. These overrides
stop that in two ways:

1. Oh The Trees You'll Grow trees (used by Oh The Biomes We've Gone) skip a tree
   when one of its logs would replace a block inside a structure, but only if the
   tree's can_logs_place_filter rejects that block. Trees that set the filter to
   minecraft:true get minecraft:replaceable instead, the filter their leaves use.
   Trees outside structures are unchanged.

2. Every other surface feature whose type is not known to place blocks only into
   air gets a final placement filter, not(lithostitched:in_structure), that skips
   it when a structure piece lies within its footprint. Structure layouts are
   decided before any feature is placed, so this also catches features placed
   before structures, such as Oh The Biomes We've Gone's ice spikes. Feature
   types this script does not know are filtered by default, so new mods are
   covered when the overrides are regenerated.

This script owns every worldgen/configured_feature and worldgen/placed_feature
file under kubejs/data: it deletes them all before writing the new set, so do not
put hand-written feature overrides there.

Run again after adding, removing or updating a worldgen mod, then `packwiz refresh`:
    python3 tools/generate_structure_clearance.py path/to/instance/mods
"""

import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KUBEJS = REPO / "kubejs"
OWNED_DIRS = ("worldgen/configured_feature", "worldgen/placed_feature")

# Feature types that only place blocks into air or replaceable blocks, or are too
# small to matter. Anything else on the surface is kept clear of structures.
SAFE_TYPES = {
    "minecraft:bamboo", "minecraft:block_column", "minecraft:cactus_flower",
    "minecraft:disk", "minecraft:flower", "minecraft:freeze_top_layer",
    "minecraft:glow_lichen", "minecraft:huge_brown_mushroom", "minecraft:huge_red_mushroom",
    "minecraft:kelp", "minecraft:leaf_litter", "minecraft:multiface_growth",
    "minecraft:no_bonemeal_flower", "minecraft:ore", "minecraft:random_patch",
    "minecraft:scattered_ore", "minecraft:sea_pickle", "minecraft:seagrass",
    "minecraft:simple_block", "minecraft:spring_feature", "minecraft:tree",
    "minecraft:vegetation_patch", "minecraft:vines", "minecraft:waterlogged_vegetation_patch",
    "farmersdelight:wild_crop", "farmersdelight:wild_rice",
    # Handled precisely by part 1 instead.
    "ohthetreesyoullgrow:tree_from_nbt_v1",
}
# Twilight Forest has its own dimension and its own structure clearance.
SKIP_NAMESPACES = {"twilightforest"}
SURFACE_HEIGHTMAPS = {
    "WORLD_SURFACE_WG", "WORLD_SURFACE", "MOTION_BLOCKING",
    "MOTION_BLOCKING_NO_LEAVES", "OCEAN_FLOOR", "OCEAN_FLOOR_WG",
}
# Horizontal clearance in blocks: footprint of most features, wider for large ones.
DEFAULT_CLEARANCE = 8
LARGE_CLEARANCE = 16
LARGE_TYPE = re.compile(r"mega|ultra|giant|church|ruins|large|spire")
# Vertical clearance in blocks, so deep structures like mineshafts don't block surface features.
VERTICAL_CLEARANCE = 24

# Pack format of Minecraft 1.21.1 data packs, for reading mods that ship pack overlays.
PACK_FORMAT = 48

OTTYG_TREE = "ohthetreesyoullgrow:tree_from_nbt_v1"
UNGUARDED_LOGS = {"type": "minecraft:true"}
GUARDED_LOGS = {"type": "minecraft:replaceable"}


def load_json(text, where):
    """Minecraft reads JSON leniently; accept comments and trailing commas too."""
    text = text.decode("utf-8-sig")
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        text = re.sub(r"//[^\n]*", "", text)
        text = re.sub(r",(\s*[}\]])", r"\1", text)
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            print(f"warning: cannot parse {where}, skipped", file=sys.stderr)
            return None


def format_range(value):
    """Pack format range of an overlay entry: an int, [min, max] or {min_inclusive, max_inclusive}."""
    if isinstance(value, int):
        return value, value
    if isinstance(value, list):
        return value[0], value[-1]
    if isinstance(value, dict):
        return value.get("min_inclusive"), value.get("max_inclusive")
    return None, None


def effective_files(jar):
    """The jar's data files as Minecraft 1.21.1 sees them: {data/... path: jar member}.

    Multi-version datapacks such as Geophilic keep outdated files in data/ and the
    1.21.1 versions in pack overlays. Overlays that support PACK_FORMAT are applied
    over data/ in the order pack.mcmeta lists them, later ones winning.
    """
    names = jar.namelist()
    files = {name: name for name in names if name.startswith("data/")}
    if "pack.mcmeta" not in names:
        return files
    meta = load_json(jar.read("pack.mcmeta"), f"{jar.filename}:pack.mcmeta") or {}
    for entry in meta.get("overlays", {}).get("entries", []):
        low, high = format_range(entry.get("formats"))
        low = entry.get("min_format", low)
        high = entry.get("max_format", high)
        if low is None or high is None or not low <= PACK_FORMAT <= high:
            continue
        prefix = entry["directory"] + "/"
        for name in names:
            if name.startswith(prefix + "data/"):
                files[name[len(prefix):]] = name
    return files


def read_worldgen(mods_dir):
    """Collect worldgen data from every jar: {kind: {id: (jar, path, json)}} plus top-level feature refs."""
    data = {"configured_feature": {}, "placed_feature": {}}
    duplicates = set()
    top_level = set()
    pattern = re.compile(r"data/([^/]+)/worldgen/(configured_feature|placed_feature)/(.+)\.json")
    for jar_path in sorted(Path(mods_dir).glob("*.jar")):
        with zipfile.ZipFile(jar_path) as jar:
            for name, member in effective_files(jar).items():
                match = pattern.fullmatch(name)
                if match:
                    ns, kind, path = match.groups()
                    parsed = load_json(jar.read(member), f"{jar_path.name}:{member}")
                    if parsed is None:
                        continue
                    key = f"{ns}:{path}"
                    if key in data[kind]:
                        duplicates.add(key)
                    data[kind][key] = (jar_path.name, name, parsed)
                elif re.fullmatch(r"data/[^/]+/worldgen/biome/.+\.json", name):
                    biome = load_json(jar.read(member), f"{jar_path.name}:{member}") or {}
                    for step in biome.get("features", []):
                        top_level.update(feature_refs(step))
                elif re.fullmatch(r"data/[^/]+/(neoforge/biome_modifier|lithostitched/worldgen_modifier)/.+\.json", name):
                    modifier = load_json(jar.read(member), f"{jar_path.name}:{member}") or {}
                    if modifier.get("type") in ("neoforge:add_features", "lithostitched:add_features"):
                        top_level.update(feature_refs(modifier.get("features")))
    return data, top_level, duplicates


def feature_refs(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [v for v in value if isinstance(v, str)]
    return []


# Feature types that only place other features. Every other type also places blocks itself.
WRAPPER_TYPES = {
    "minecraft:random_selector", "minecraft:simple_random_selector",
    "minecraft:random_boolean_selector", "minecraft:weighted_random_selector",
    "minecraft:sequence", "lithostitched:placed", "lithostitched:composite",
    "lithostitched:weighted_selector",
}


def leaf_types(feature, data, depth=0):
    """Types of the configured features that place blocks, following wrappers and nested features.

    Vanilla features are not in the jars and count as safe: vanilla features check
    what they replace. A wrapper whose references cannot be followed counts as its
    own type, so it is kept clear of structures.
    """
    if depth > 16:
        return set()
    if isinstance(feature, str):
        for kind in ("configured_feature", "placed_feature"):
            if feature in data[kind]:
                return leaf_types(data[kind][feature][2], data, depth + 1)
        return set()
    if not isinstance(feature, dict):
        return set()
    if "feature" in feature and "placement" in feature:
        return leaf_types(feature["feature"], data, depth + 1)
    found = set()
    references = 0
    own = feature.get("type", "?")
    # Weighted selectors list their features as {"data": feature, "weight": n}.
    reference_keys = {"feature", "features"} | ({"data"} if own in WRAPPER_TYPES else set())

    def walk(node, key=None):
        nonlocal references
        if isinstance(node, dict):
            if ("feature" in node and "placement" in node) or ("type" in node and isinstance(node.get("config"), dict)):
                references += 1
                found.update(leaf_types(node, data, depth + 1))
                return
            for k, value in node.items():
                walk(value, k)
        elif isinstance(node, list):
            for value in node:
                walk(value, key)
        elif isinstance(node, str) and key in reference_keys:
            references += 1
            found.update(leaf_types(node, data, depth + 1))

    walk(feature.get("config", {}))
    if own not in WRAPPER_TYPES or not references:
        found.add(own)
    return found


def is_surface(placement):
    return any(m.get("type") == "minecraft:heightmap" and m.get("heightmap") in SURFACE_HEIGHTMAPS for m in placement)


def write(path, value):
    out = KUBEJS / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(value, indent=2) + "\n")


def main(mods_dir):
    data, top_level, duplicates = read_worldgen(mods_dir)
    for namespace in (KUBEJS / "data").glob("*"):
        for owned in OWNED_DIRS:
            if (namespace / owned).exists():
                shutil.rmtree(namespace / owned)

    trees = 0
    for key, (_, path, feature) in sorted(data["configured_feature"].items()):
        if feature.get("type") == OTTYG_TREE and feature["config"].get("can_logs_place_filter") == UNGUARDED_LOGS:
            feature["config"]["can_logs_place_filter"] = GUARDED_LOGS
            write(path, feature)
            trees += 1

    guarded = {}
    for key in sorted(top_level):
        if key not in data["placed_feature"] or key.split(":")[0] in SKIP_NAMESPACES:
            continue
        jar, path, placed = data["placed_feature"][key]
        placement = placed.get("placement", [])
        if "lithostitched:in_structure" in json.dumps(placed) or not is_surface(placement):
            continue
        unsafe = sorted(t for t in leaf_types(placed["feature"], data) if t not in SAFE_TYPES)
        if not unsafe:
            continue
        if key in duplicates:
            print(f"warning: {key} is defined more than once, left unchanged", file=sys.stderr)
            continue
        horizontal = LARGE_CLEARANCE if any(LARGE_TYPE.search(t) for t in unsafe) else DEFAULT_CLEARANCE
        placement.append({
            "type": "minecraft:block_predicate_filter",
            "predicate": {
                "type": "minecraft:not",
                "predicate": {
                    "type": "lithostitched:in_structure",
                    "search_range": {"horizontal": horizontal, "vertical": VERTICAL_CLEARANCE},
                },
            },
        })
        write(path, placed)
        guarded.setdefault(jar, []).append(f"{key} ({', '.join(unsafe)})")

    print(f"Oh The Trees You'll Grow trees with structure-safe logs: {trees}")
    print(f"Surface features kept clear of structures: {sum(map(len, guarded.values()))}")
    for jar, keys in guarded.items():
        print(f"\n{jar}:")
        for key in keys:
            print(f"  {key}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
