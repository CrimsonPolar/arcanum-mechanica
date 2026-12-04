"""List mods in the pack that no other mod requires, to find orphaned dependencies.

Packwiz does not track why a mod was added, so removing a mod can leave its
libraries behind. This script reads the dependencies each jar declares in its
neoforge.mods.toml (or fabric.mod.json for Fabric-only jars) and reports:

1. Library-like mods that no other mod requires, with the mods that list them as
   optional. These are the likely orphans. The library filter goes by name, so a
   standalone mod with "core" or "lib" in its name can show up here too.
2. Every other mod that nothing requires. These are normally content mods.
3. Required mod ids that no mod in the pack provides.

Jar-in-jar mods count as provided by the jar that bundles them. The script only
knows what jars declare: a mod that uses another without declaring it is missed.
The instance's jars must match the pack, so sync the instance first.

Run from the repository root:
    python3 tools/find_orphaned_mods.py path/to/instance/mods
"""

import io
import json
import re
import sys
import tomllib
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOADER_IDS = {"minecraft", "neoforge", "forge", "java", "fabricloader", "fabric", "fabric-api", "connectormod"}
FORGE_TOMLS = ("META-INF/neoforge.mods.toml", "META-INF/mods.toml")
NESTED_JAR_DIRS = ("META-INF/jarjar/", "META-INF/jars/")
LIBRARY_LIKE = re.compile(
    r"lib|api|core|config|framework|platform|architectury|balm|collective|kotlin|"
    r"geckolib|curios|moonlight|monolib|player.?animator|terrablender|lithostitched|"
    r"resourceful|prickle|mezz|forgified|baguette|corgi|fzzy|bookshelf|puzzles|data-anchor|"
    r"shatterbyte|particle-core|lionfish|ferret",
    re.I,
)


def read_jar(jar):
    """Return (provided mod ids, required mod ids, optional mod ids) for a jar."""
    provides, requires, optional = set(), set(), set()
    with zipfile.ZipFile(jar) as outer:
        archives = [outer]
        for name in outer.namelist():
            if name.startswith(NESTED_JAR_DIRS) and name.endswith(".jar"):
                try:
                    archives.append(zipfile.ZipFile(io.BytesIO(outer.read(name))))
                except zipfile.BadZipFile:
                    pass
        for index, archive in enumerate(archives):
            is_outer = index == 0
            names = set(archive.namelist())
            forge_toml = next((t for t in FORGE_TOMLS if t in names), None)
            if forge_toml:
                try:
                    meta = tomllib.loads(archive.read(forge_toml).decode("utf-8", "replace"))
                except tomllib.TOMLDecodeError as error:
                    print(f"warning: cannot parse {forge_toml} in {jar.name}: {error}", file=sys.stderr)
                    continue
                provides.update(mod["modId"] for mod in meta.get("mods", []))
                if is_outer:
                    for deps in meta.get("dependencies", {}).values():
                        for dep in deps:
                            default = "required" if dep.get("mandatory", False) else "optional"
                            kind = dep.get("type", default).lower()
                            if kind == "required":
                                requires.add(dep["modId"])
                            elif kind == "optional":
                                optional.add(dep["modId"])
            elif "fabric.mod.json" in names:
                # Multi-loader jars run as NeoForge mods, so fabric.mod.json counts
                # only when the jar has no NeoForge metadata.
                try:
                    meta = json.loads(archive.read("fabric.mod.json"), strict=False)
                except json.JSONDecodeError:
                    continue
                provides.add(meta["id"])
                provides.update(meta.get("provides", []))
                if is_outer:
                    requires.update(meta.get("depends", {}))
                    optional.update(meta.get("suggests", {}))
    return provides, requires - LOADER_IDS, optional - LOADER_IDS


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    jars_dir = Path(sys.argv[1])

    mods = {}
    for pw in sorted((REPO / "mods").glob("*.pw.toml")):
        meta = tomllib.loads(pw.read_text())
        slug = pw.name.removesuffix(".pw.toml")
        jar = jars_dir / meta["filename"]
        if not jar.is_file():
            sys.exit(f"{jar} is missing: sync the instance with the pack first")
        provides, requires, optional = read_jar(jar)
        mods[slug] = {"name": meta["name"], "provides": provides, "requires": requires, "optional": optional}

    provider = {}
    for slug, mod in mods.items():
        for mod_id in mod["provides"]:
            provider.setdefault(mod_id, slug)

    dependents = {slug: set() for slug in mods}
    missing = []
    for slug, mod in mods.items():
        for mod_id in mod["requires"]:
            owner = provider.get(mod_id)
            if owner is None:
                missing.append((slug, mod_id))
            elif owner != slug:
                dependents[owner].add(slug)

    unrequired = [slug for slug in mods if not dependents[slug]]
    libraries = [slug for slug in unrequired if LIBRARY_LIKE.search(slug)]
    others = [slug for slug in unrequired if not LIBRARY_LIKE.search(slug)]

    print("== Library-like mods nothing requires (likely orphans) ==")
    for slug in libraries:
        optional_for = sorted(
            other for other, mod in mods.items() if other != slug and mod["optional"] & mods[slug]["provides"]
        )
        print(f"  {slug}  ({mods[slug]['name']})  optional for: {', '.join(optional_for) or 'nothing'}")

    print("\n== Other mods nothing requires (normally content mods) ==")
    print("  " + ", ".join(others))

    print("\n== Required mod ids that no mod in the pack provides ==")
    for slug, mod_id in sorted(missing):
        print(f"  {slug} requires {mod_id}")
    if not missing:
        print("  none")


if __name__ == "__main__":
    main()
