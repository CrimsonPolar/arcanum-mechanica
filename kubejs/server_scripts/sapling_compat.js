// Trees duplicated across mods: craft one mod's sapling into the other's, both ways.

// Recipe IDs keep the names the old datapack used, such as pine_sapling_bwg_to_ru.
const SAPLING_PAIRS = [
  { wood: 'baobab', a: 'biomeswevegone', b: 'regions_unexplored', aName: 'bwg', bName: 'ru' },
  { wood: 'pine', a: 'biomeswevegone', b: 'regions_unexplored', aName: 'bwg', bName: 'ru' },
  { wood: 'redwood', a: 'biomeswevegone', b: 'regions_unexplored', aName: 'bwg', bName: 'ru' },
  { wood: 'mahogany', a: 'biomeswevegone', b: 'hexerei', aName: 'bwg', bName: 'hexerei' },
  { wood: 'ironwood', a: 'biomeswevegone', b: 'twilightdelight', aName: 'bwg', bName: 'twilightdelight' },
]

ServerEvents.recipes(event => {
  for (let pair of SAPLING_PAIRS) {
    let saplingA = `${pair.a}:${pair.wood}_sapling`
    let saplingB = `${pair.b}:${pair.wood}_sapling`
    let group = `arcanum_mechanica_${pair.wood}_sapling`
    event.shapeless(saplingB, [saplingA])
      .group(group)
      .id(`arcanum_mechanica:${pair.wood}_sapling_${pair.aName}_to_${pair.bName}`)
    event.shapeless(saplingA, [saplingB])
      .group(group)
      .id(`arcanum_mechanica:${pair.wood}_sapling_${pair.bName}_to_${pair.aName}`)
  }
})
