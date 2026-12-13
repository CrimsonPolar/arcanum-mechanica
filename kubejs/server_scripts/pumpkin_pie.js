// Vanilla/Naturalist, Vanilla Backport and Oh The Biomes We've Gone each add a
// pumpkin pie recipe. Keep one that accepts either pumpkin.

ServerEvents.recipes(event => {
  event.remove({ id: 'minecraft:pumpkin_pie' })
  event.remove({ id: 'naturalist:pumpkin_pie' })
  event.remove({ id: 'vanillabackport:pumpkin_pie' })
  event.remove({ id: 'biomeswevegone:pumpkin_pie' })

  event.shapeless('minecraft:pumpkin_pie', [
    ['minecraft:pumpkin', 'biomeswevegone:pale_pumpkin'],
    'minecraft:sugar',
    '#c:eggs',
  ]).id('minecraft:pumpkin_pie')
})
