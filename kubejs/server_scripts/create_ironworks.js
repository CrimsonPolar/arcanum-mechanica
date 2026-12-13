// Create: Ironworks recipes that Arcanum Mechanica turns off.

ServerEvents.recipes(event => {
  // Hammers: Simplest Hammers is the only source of 3x3 hammers.
  event.remove({ id: /^create_ironworks:tools\/hammer\// })
  event.remove({ id: /^create_ironworks:misc\/compat\/better_smithing_upgrades\/\w+_hammer_smithing$/ })

  // Copper armor: Vanilla Backport's copper armor is used instead.
  for (let piece of ['helmet', 'chestplate', 'leggings', 'boots']) {
    event.remove({ id: `create_ironworks:armor/${piece}/copper` })
  }
})
