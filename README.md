# Arcanum Mechanica

Magic-focused modpack for Minecraft 1.21.1 on NeoForge 21.1.266.

## Requirements

- **Java 21.**
- **6–8 GB of RAM** allocated to the game is recommended.

## Installation

Download the modpack client zip (for example `Arcanum Mechanica-0.1.0-alpha-client.zip`) from the assets of the [latest release](https://github.com/CrimsonPolar/magecraft/releases/latest). You do not need to unzip it. Launchers will import the zip directly.

*Note: the server zip file is ***only*** for server hosting. It is missing key mods for the Minecraft client and should not be installed with Prism or Curseforge.*

### Prism Launcher (Recommended)

1. Click **Add Instance**, then choose **Import** on the left.
2. Click **Browse**, select the zip, and click **OK**. Prism downloads NeoForge and all mods.
3. Select the new **Arcanum Mechanica** instance and click **Edit**, then open **Settings**.
4. On the **Java** tab, check **Memory** and set **Maximum memory allocation** to 6144–8192 MiB.
5. Close the window and click **Launch**.

### CurseForge

1. Open **Minecraft** in the CurseForge app.
2. Go to **My Modpacks** and select **Import**.
3. Select **Choose .zip file** and find the zip you downloaded.
4. Right-click on the profile and select **Profile Options**.
5. Under **Memory Settings**, select **Custom RAM Allocation**. Allocate an amount between 6144 and 8192MB. Select **Done**.
6. Click **Play** on the profile.

To update, import the zip from the new release the same way. Always back up your `saves` folder before updating.

## Known Issues

- **Create: Aeronautics** has a bug with Iris where the Hot Air Envelope breaks the Ponder menu when shaders are enabled. Press **K** to disable your shaders.

## Building from Source

Ensure you have the [`packwiz`](https://github.com/packwiz/packwiz) cli tool installed. Navigate to the root directory of this repository and run `make`.

## Mods

Library mods that only exist to support other mods are not listed.

### Magic

- [**Ars Nouveau**](https://www.curseforge.com/projects/401955): craft your own spells from glyphs, with familiars, rituals, and mana-powered automation.
  - [**Ars Elemental**](https://www.curseforge.com/projects/561470): elemental schools, foci, and armor.
  - [**Ars Affinity**](https://www.curseforge.com/projects/1319260): perks for specializing in a school of magic.
  - [**Ars Additions**](https://www.curseforge.com/projects/974408): New structures, decorations, spell glyphs, automation tools, and QoL items.
  - [**StarbuncleMania**](https://www.curseforge.com/projects/746215): more jobs for Starbuncles and other familiars.
  - [**Ars Creo**](https://www.curseforge.com/projects/575698) and [**Ars Technica**](https://www.curseforge.com/projects/1096161): Create integration and tech-magic items.
  - [**Ars Sable**](https://www.curseforge.com/projects/1565815): compatibility with Create Aeronautics' physics.
  - [**Ars 'n Spells**](https://www.curseforge.com/projects/1447914): links Ars Nouveau and Iron's Spells 'n Spellbooks.
- [**Iron's Spells 'n Spellbooks**](https://www.curseforge.com/projects/855414): spellbooks, scrolls, schools of magic and spellcasting bosses.
- [**Hexerei**](https://www.curseforge.com/projects/548599): witchcraft with herbs, cauldron brewing, brooms, and witchy decor.
- [**Relics**](https://www.curseforge.com/projects/445274): rare artifacts that level up as you use them.
  - [**Reliquified Ars Nouveau**](https://www.curseforge.com/projects/1196449) and [**Reliquified Iron's Spells 'n Spellbooks**](https://www.curseforge.com/projects/1216851): relics for each magic mod.

### Technology

- [**Create**](https://www.curseforge.com/projects/328085): mechanical contraptions, from simple machines to full factories.
  - [**Create Aeronautics**](https://www.curseforge.com/projects/676721) and [**Automated Logistics**](https://www.curseforge.com/projects/1537420): physics-based airships and the logistics to automate them.
  - [**Create Loconautics**](https://www.curseforge.com/projects/1793084) physics-based trains.
  - [**Enchantment Industry**](https://www.curseforge.com/projects/688768): automated enchanting and experience handling.
  - [**Ultimate Factory**](https://www.curseforge.com/projects/978125): recipes for making resources renewable.
  - [**Create Ironworks**](https://www.curseforge.com/projects/1068172): Adds new materials, along with equipment and armor. Most importantly, adds the beloved paxel.
  - [**Aquatic Ambitions**](https://www.curseforge.com/projects/1005676): underwater machines and diving gear.
  - [**Central Kitchen**](https://www.curseforge.com/projects/820977) and [**Slice & Dice**](https://www.curseforge.com/projects/659674): automated Farmer's Delight cooking.
  - [**Bells & Whistles**](https://www.curseforge.com/projects/905040), [**Connected**](https://www.curseforge.com/projects/947914), [**Copycats+**](https://www.curseforge.com/projects/968398) and [**Create Deco**](https://www.curseforge.com/projects/509285): extra components and decorative blocks.

### Exploration and world generation

- [**Oh The Biomes We've Gone**](https://www.curseforge.com/projects/1070751), [**Regions Unexplored**](https://www.curseforge.com/projects/659110) and [**Geophilic**](https://www.curseforge.com/projects/711216): new and overhauled biomes.
- **YUNG's** [Better Dungeons](https://www.curseforge.com/projects/1015112), [Better Mineshafts](https://www.curseforge.com/projects/1015096), [Better Strongholds](https://www.curseforge.com/projects/1015105), [Better Desert Temples](https://www.curseforge.com/projects/1015114), [Better Jungle Temples](https://www.curseforge.com/projects/1015123), [Better Witch Huts](https://www.curseforge.com/projects/1015144), [Better Nether Fortresses](https://www.curseforge.com/projects/1015118), [Better Ocean Monuments](https://www.curseforge.com/projects/1015115), [Better End Island](https://www.curseforge.com/projects/1015127), [Bridges](https://www.curseforge.com/projects/1015149), [Extras](https://www.curseforge.com/projects/1015146) and [Cave Biomes](https://www.curseforge.com/projects/1111586): overhauled structures and caves.
- [**Towers of the Wild**](https://www.curseforge.com/projects/859365): Adds BoTW style towers around the map with loot and a waystone at the top of each one.
- [**Better Villages**](https://www.curseforge.com/projects/525480): nicer villages, pretty self explanatory.
- [**The Twilight Forest**](https://www.curseforge.com/projects/227639): a brand new dimension with bosses and dungeons.
- [**L_Ender's Cataclysm**](https://www.curseforge.com/projects/551586): challenging bosses and their structures.
- [**Lootr**](https://www.curseforge.com/projects/361276): every player gets their own loot from structure chests.
- [**Waystones**](https://www.curseforge.com/projects/245755): teleport between waystones you have found.

### Creatures

- [**Naturalist**](https://www.curseforge.com/projects/627986): tons of new wildlife (Some are even tameable!)
- [**Aquaculture 2**](https://www.curseforge.com/projects/60028): new fish, fishing rods and fishing loot.
- [**Friends & Foes**](https://www.curseforge.com/projects/602059): mob vote mobs that were never added.
- [**Vanilla Backport**](https://www.curseforge.com/projects/417430): features from newer Minecraft versions, such as the copper golem.
- [**Ribbits**](https://www.curseforge.com/projects/622967): cute af frog villages in swamps.
- [**Goblin Traders**](https://www.curseforge.com/projects/363703): rare traveling traders in caves and the nether.
- [**Ghosts**](https://www.curseforge.com/projects/602665): adds some friendly ghosts that sometimes spawn at night.

### Food

- [**Farmer's Delight**](https://www.curseforge.com/projects/398521): farming and cooking.
  - [**Aquaculture Delight**](https://www.curseforge.com/projects/961988), [**Naturalist Delight**](https://www.curseforge.com/projects/1236964), [**Cataclysm Delight**](https://www.curseforge.com/projects/1165928) and [**Twilight's Flavors & Delight**](https://www.curseforge.com/projects/871735): cooking with ingredients from those mods.

### Storage

- [**Sophisticated Backpacks**](https://www.curseforge.com/projects/422301) and [**Sophisticated Storage**](https://www.curseforge.com/projects/619320): upgradable backpacks, chests, and barrels.
  - Addons: [**Backpacks Create Integration**](https://www.curseforge.com/projects/1238567), [**Storage Create Integration**](https://www.curseforge.com/projects/1226755), [**Storage in Motion**](https://www.curseforge.com/projects/1166930) and [**Item Actions**](https://www.curseforge.com/projects/1419142).

### Visuals

- [**Iris**](https://www.curseforge.com/projects/455508) with the [**Complementary Reimagined**](https://www.curseforge.com/projects/627557) shader, and [**Euphoria Patches**](https://www.curseforge.com/projects/915902).
- [**Fresh Animations**](https://www.curseforge.com/projects/453763) and [**Fresh Animations Player Extension**](https://www.curseforge.com/projects/1281029) (through [**Entity Model Features**](https://www.curseforge.com/projects/844662) and [**Entity Texture Features**](https://www.curseforge.com/projects/568563)), [**Continuity**](https://www.curseforge.com/projects/531351) connected textures, and [**Subtle Effects**](https://www.curseforge.com/projects/1023913) ambient particles.
- Resource packs: [**Cataclysm Reimagined**](https://www.curseforge.com/projects/1212044), [**Cubic Sun & Moon**](https://www.curseforge.com/projects/1241234), [**New Glowing Ores**](https://www.curseforge.com/projects/597127) and [**Brass-ified Create Style Ars Nouveau**](https://www.curseforge.com/projects/934703).

### Quality of life

- [**JEI**](https://www.curseforge.com/projects/238222) and [**Just Enough Resources**](https://www.curseforge.com/projects/240630): recipe and drop lookup.
- [**Jade**](https://www.curseforge.com/projects/324717): shows what you are looking at.
- [**AppleSkin**](https://www.curseforge.com/projects/248787): hunger and saturation details.
- [**Enchantment Descriptions**](https://www.curseforge.com/projects/250419): explains enchantments in tooltips.
- [**Xaero's Minimap**](https://www.curseforge.com/projects/263420) and [**Xaero's World Map**](https://www.curseforge.com/projects/317780).
- [**Explorer's Compass**](https://www.curseforge.com/projects/491794) and [**Nature's Compass**](https://www.curseforge.com/projects/252848): locate structures and biomes.
- [**Corpse**](https://www.curseforge.com/projects/316582): keeps your items in a corpse when you die.
  - Curios items, such as relics, go to the corpse's **Additional Items** page and are not drawn on the corpse's body. [**Corpse x Curios API Compat**](https://www.curseforge.com/projects/1138130) puts them back in their original slots when you press **Transfer Items**.
- [**Inventory Essentials**](https://www.curseforge.com/projects/368825): faster inventory management.
- [**Polymorph**](https://www.curseforge.com/projects/388800): choose between conflicting recipes.
- [**Dis-Enchanting Table**](https://www.curseforge.com/projects/933354): move enchantments onto books.
- [**Falling Tree**](https://www.curseforge.com/projects/349559): faster tree chopping
- [**Simplest Hammers**](https://www.curseforge.com/projects/982105) and [**Simplest Excavators**](https://www.curseforge.com/projects/983663): Adds the incredible hammer and excavator tools to mine/dig 3x3 with ease.
- [**Chipped**](https://www.curseforge.com/projects/456956): decorative variants of vanilla blocks.
- [**Ping Wheel**](https://www.curseforge.com/projects/734339), [**Chat Heads**](https://www.curseforge.com/projects/407206), [**Emojiful**](https://www.curseforge.com/projects/284324) and [**Essential**](https://www.curseforge.com/projects/546670): multiplayer communication and hosting.
- [**Pick Up Notifier**](https://www.curseforge.com/projects/351441), [**Controlling**](https://www.curseforge.com/projects/250398), [**YUNG's Menu Tweaks**](https://www.curseforge.com/projects/1015152), [**Fast Item Frames**](https://www.curseforge.com/projects/1210171) and [**Fast Paintings**](https://www.curseforge.com/projects/883287): smaller tweaks.
- [**No Chat Reports**](https://www.curseforge.com/projects/634062): removes chat reporting.
- Performance: [**C2ME**](https://www.curseforge.com/projects/533097) (multithreaded world generation), [**Sodium**](https://www.curseforge.com/projects/394468), [**Lithium**](https://www.curseforge.com/projects/360438), [**ModernFix**](https://www.curseforge.com/projects/790626), [**FerriteCore**](https://www.curseforge.com/projects/429235), [**ImmediatelyFast**](https://www.curseforge.com/projects/686911), [**Entity Culling**](https://www.curseforge.com/projects/448233), [**Dynamic FPS**](https://www.curseforge.com/projects/335493), [**Create Better FPS**](https://www.curseforge.com/projects/1217518), [**Particle Core**](https://www.curseforge.com/projects/985426), [**Clumps**](https://www.curseforge.com/projects/256717) and [**AllTheLeaks**](https://www.curseforge.com/projects/1091339).

## Configuration changes

Arcanum Mechanica changes the settings below. Settings that are not listed use the mod's default value.
Data and resource changes are made with KubeJS and apply to every world automatically. Recipes and tags are scripts in `kubejs/server_scripts`. Loot table, worldgen and biome tag overrides are JSON files in `kubejs/data`, and textures and names are in `kubejs/assets`.

### Aquaculture 2 and Naturalist

Both mods add catfish, piranhas, and jellyfish. `kubejs/server_scripts/fish_compat.js` and the Aquaculture and Naturalist loot table and biome modifier overrides in `kubejs/data` remove the conflict, preferring the naturalist mobs:

- Aquaculture catfish, piranhas, and jellyfish do not spawn. Naturalist's versions spawn instead.
- Fishing with Aquaculture gives Naturalist catfish and piranhas instead of Aquaculture's.
- Aquaculture catfish and piranha mobs drop their Naturalist equivalents.
  - This is an escape hatch in case they can still somehow be acquired.
- Naturalist jellyfish now drop the Aquaculture jellyfish item instead of slime balls. Note that this item can be smelted into slime balls.
- Both mods' catfish and piranhas can be cooked into Naturalist cooked fish in a furnace, smoker or
  campfire.
- Naturalist catfish and piranhas are tagged as raw fish (`c:foods/raw_catfish`,
  `c:foods/raw_piranha`), so other mods' recipes accept them. Aquaculture Delight can fillet Naturalist piranhas.

### Ars Additions

Ars Additions places Nexus Towers in every biome that can have a ruined portal, oceans included. The tower is placed on the water surface, so in oceans it stands awkwardly in open water. `kubejs/data/ars_additions/tags/worldgen/biome/has_structure/nexus_tower.json` removes every biome tagged `#minecraft:is_ocean` or `#c:is_ocean` from `#ars_additions:has_structure/nexus_tower`:

| Mod | Spawn biomes removed |
| --- | --- |
| Minecraft | All oceans, including frozen, cold, lukewarm, warm and deep variants |
| Oh The Biomes We've Gone | Dead Sea, Lush Stacks |
| Regions Unexplored | Hyacinth Deeps, Rocky Reef |

### Falling Tree

`config/fallingtree.json`

| Setting | Default | Arcanum Mechanica |
| --- | --- | --- |
| `maxSize` | `100` | `200` |

This increases the maximum size tree that can be instantaneously felled to 200 blocks. The biome mods added have trees that can be much larger than the default of 100.

Friendly tip, you can prevent the felling behavior by crouching while chopping logs.

### Friends & Foes

`config/friendsandfoes.json`:

| Setting | Default | Arcanum Mechanica |
| --- | --- | --- |
| `enableCopperGolem` | `true` | `false` |
| `generateCopperGolemWorkstationStructureInVillages` | `true` | `false` |
| `generateCopperGolemInAncientCity` | `true` | `false` |
| `enableCopperGolemsInTrialChambers` | `true` | `false` |
| `enableLightningRodOxidation` | `true` | `false` |
| `enableCrab` | `true` | `false` |
| `enableCrabSpawn` | `true` | `false` |

Vanilla Backport provides the copper golem and crab mobs instead.

### Hexerei

`kubejs/server_scripts/hexerei_tags.js` gives the mahogany, willow, and witch hazel chests the missing `c:chests/wooden` block and item tags. Sophisticated Storage needs this tag to upgrade the chests. Lootr has been configured to not replace them in structures, see [Lootr](#lootr).

Hexerei adds more storage blocks than these chests, but they did not get the same treatment because they have unique storage interfaces. This makes them incompatible with Lootr's replacement and Sohpisticated Storage's upgrades.

The structure set overrides in `kubejs/data/hexerei`, with the structure set tags in `kubejs/data/arcanum_mechanica`, stop Hexerei's structures from generating on top of villages. It switches each Hexerei structure set to YUNG's API's `yungsapi:enhanced_random_spread` placement, which can avoid several structure sets at once. Spacing, separation, and salt are unchanged.

| Structure set | Avoids (within 10 chunks) |
| --- | --- |
| `dark_coven`, `nature_coven` | Villages |
| `witch_hut` | Villages, Dark Coven |
| `baba_yaga_hut`, `owl_post_office` | Villages, Nature Coven |

In Hexerei, the Witch Hut already avoided the Dark Coven, and the Baba Yaga Hut and Owl Post Office already avoided the Nature Coven. The overrides keep those rules and add villages.

### Lootr

`config/lootr-common.toml`:

| Setting | Default | Arcanum Mechanica |
| --- | --- | --- |
| `loot_modid_blacklist` | `[]` | `["hexerei"]` |

Lootr does not convert containers that use Hexerei's loot tables, so the chests in Hexerei's covens, huts, and post office keep their normal shared loot. Hexerei's structures only use Hexerei's own loot tables.

### New Glowing Ores

New Glowing Ores ships its Create glow textures in `assets/create/textures/` instead of `assets/create/textures/block/`, next to Create's own textures, so zinc ore does not glow. `kubejs/assets/create/textures/block` contains copies of those textures at the correct paths:

- `zinc_ore_e.png`
- `deepslate_zinc_ore_e.png`
- `raw_zinc_block_e.png`

The textures are by GridExpert and are unchanged. They are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); the license and a credits file are in `kubejs/assets/create/new_glowing_ores`. This fix will be removed once New Glowing Ores puts the textures in the right folder.

### Oh the Biomes We've Gone

| Setting | Default | Arcanum Mechanica |
| --- | --- | --- |
| `eroded_borealis` | `false` | `true` |

Enables the Eroded Borealis biome because I think it's cool :)

| Biome | Default | Arcanum Mechanica |
| --- | --- | --- |
| `redwood_thicket` | `true` | `false` |

Disables the Redwood Thicket because Regions Unexplored has its own Redwoods and Sparse Redwoods biomes with the same tree. Oh The Biomes We've Gone's redwood sapling can still be made from Regions Unexplored's through the sapling conversions.

### Sapling conversions

Some trees and their biomes were duplicated in the included mods. `kubejs/server_scripts/sapling_compat.js` adds shapeless recipes that turn one mod's sapling into the other's in both directions. This is so that all wood variants are accessible, even if they don't spawn naturally.

| Sapling | Mods |
| --- | --- |
| Baobab, pine, redwood | Oh The Biomes We've Gone ↔ Regions Unexplored |
| Mahogany | Oh The Biomes We've Gone ↔ Hexerei |
| Ironwood | Oh The Biomes We've Gone ↔ Twilight Delight |

Only one mod's version of some of these trees grows in the world, so the conversions are the only way to get the other one:

- Baobab grows only in Oh The Biomes We've Gone's Baobab Savanna, because Regions Unexplored's is disabled.
- Redwood grows only in Regions Unexplored's Redwoods and Sparse Redwoods, because Oh The Biomes We've Gone's Redwood Thicket is disabled.
- Twilight Delight's ironwood never generates naturally.

Both mods' pines and mahoganies grow in the world.

### Wood names

Some wood types are added by more than one mod, and all versions are kept. To tell them apart, the language files in `kubejs/assets` rename each mod's blocks and items (English only):

| Wood | Mod | Name |
| --- | --- | --- |
| Willow | Hexerei | Witch Willow |
| Willow | Oh The Biomes We've Gone | Bayou Willow |
| Willow | Regions Unexplored | Weeping Willow |
| Mangrove | The Twilight Forest | Twilight Mangrove |
| Palm | Oh The Biomes We've Gone | Beach Palm |
| Maple | Oh The Biomes We've Gone | Black Maple |
| Cypress | Oh The Biomes We've Gone | Bald Cypress |
| Cypress | Regions Unexplored | Pond Cypress |
| Witch hazel | Oh The Biomes We've Gone | Weeping Hazel |

The items that are crafted from these blocks have also had their names updated.

### Regions Unexplored

`config/regions_unexplored/common.json`:

| Biome | Default `enabled` | Arcanum Mechanica |
| --- | --- | --- |
| `baobab_savanna` | `true` | `false` |

Disables the Baobab Savanna because Oh The Biomes We've Gone has its own Baobab Savanna with the same tree. Regions Unexplored's baobab sapling can still be made from Oh The Biomes We've Gone's through the sapling conversions.

### Sophisticated Backpacks

`config/sophisticatedbackpacks-server.toml`:

| Setting | Default | Arcanum Mechanica |
| --- | --- | --- |
| `entityBackpackAdditions.chance` | `0.01` | `0.0` |

Disables mobs from spawning with backpacks. These backpacks always have the Jukebox upgrade and suddenly play very loud music.

### Structure clearance

Worldgen features from mods can generate inside structures. For example, trees grow through village houses, and boulders, ice spikes and spires stand inside them. The `configured_feature` and `placed_feature` overrides in `kubejs/data` prevent this for Oh the Biomes We've Gone, Regions Unexplored, Geophilic, YUNG's Extras, Naturalist and Ars Nouveau/Ars Elemental features:

- **Oh the Biomes We've Gone trees.** Oh The Trees You'll Grow skips a tree when one of its logs would replace a structure block, but only if the tree's `can_logs_place_filter` rejects that block. Oh the Biomes We've Gone sets that filter to `minecraft:true` on 278 of its trees, so the check never skipped any. The overrides set it to `minecraft:replaceable`, so these trees still grow right up to structures without growing through them.
- **Everything else on the surface.** 152 surface features that are not known to place blocks only into air get a final placement filter, `not(lithostitched:in_structure)`. That filter skips the feature when a structure piece is within 8 blocks of it horizontally, 16 blocks for large ones such as giant trees and spires, and 24 blocks vertically. This includes rocks, boulders, spikes, spires, basalt columns, fallen trees, Regions Unexplored trees, giant pumpkins, ant hills and YUNG's Extras desert and swamp decorations. Structure layouts are chosen before features generate, so the filter also catches features that generate before structures, such as Oh the Biomes We've Gone's ice spikes. Vanilla features, flowers, grass and other small plants are unchanged.

`tools/generate_structure_clearance.py` builds these overrides from the mod jars. It owns every `worldgen/configured_feature` and `worldgen/placed_feature` file in `kubejs/data` and replaces them all when it runs. Feature types it doesn't recognize are kept clear of structures by default, so a newly added worldgen mod is covered once the overrides are regenerated. After adding, removing or updating a worldgen mod, run `python3 tools/generate_structure_clearance.py <instance>/mods` and then `packwiz refresh`.

### Subtle Effects

`config/subtle_effects/items.toml`:

| Setting | Default | Arcanum Mechanica |
| --- | --- | --- |
| `itemRarity.particlesDisplayType` | `ON` | `OFF` |

Disables the unconfigured rarity particles that Subtle Effects has on by default.

### Towers of the Wild

The structure set overrides in `kubejs/data/totw_modded/worldgen/structure_set` make towers rarer in every dimension (overworld, Nether,
End, Aether, Twilight Forest, Everbright, Everdawn, Ratlantis, and planets):

| Setting | Default | Arcanum Mechanica |
| --- | --- | --- |
| `spacing` | 45 chunks | 80 chunks |
| `separation` | 25 chunks | 40 chunks |

`kubejs/data/totw_modded/tags/worldgen/biome/has_structure/ice_tower.json` keeps ice towers out of deep oceans. The ice tower's biome tag includes `#c:is_cold/overworld`, which contains the deep cold and deep frozen oceans, so ice towers could stand in open water. The override removes every biome tagged `#c:is_deep_ocean` from `#totw_modded:has_structure/ice_tower`.
