// Aquaculture 2 and Naturalist both add catfish and piranhas; Naturalist's are kept.
// Spawn and loot table overrides are JSON under kubejs/data/aquaculture and
// kubejs/data/naturalist.

ServerEvents.recipes(event => {
  // Both mods' raw fish cook into Naturalist's cooked fish.
  // Recipe IDs and cooking times match Naturalist's own recipes, which these replace.
  for (let fish of ['catfish', 'piranha']) {
    let raw = [`naturalist:${fish}`, `aquaculture:${fish}`]
    let cooked = `naturalist:cooked_${fish}`

    event.remove({ id: cooked })
    event.smelting(cooked, raw).xp(0.35).cookingTime(200).id(cooked)

    event.remove({ id: `${cooked}_from_smoking` })
    event.smoking(cooked, raw).xp(0.35).cookingTime(100).id(`${cooked}_from_smoking`)

    event.remove({ id: `${cooked}_from_campfire_cooking` })
    event.campfireCooking(cooked, raw).xp(0.35).cookingTime(600).id(`${cooked}_from_campfire_cooking`)
  }
})

ServerEvents.tags('item', event => {
  event.add('c:foods/raw_catfish', 'naturalist:catfish')
  event.add('c:foods/raw_piranha', 'naturalist:piranha')
  event.add('aquaculturedelight:fillet_one', 'naturalist:piranha')
  event.add('naturalist:giant_isopod_food', 'aquaculture:catfish')
  event.add('naturalist:great_white_shark_food_items', 'aquaculture:catfish')
})
