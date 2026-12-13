// Ars Additions' Jar of Miner's Wisdom is removed from Arcanum Mechanica.
// The item stays registered (Ars Additions has no option to turn it off), so
// copies that players already own are deleted wherever the server sees them.
// It is in no loot table or code-based loot, so it cannot drop.
// Startup and client halves: kubejs/startup_scripts/xp_jar_removal.js and
// kubejs/client_scripts/xp_jar_removal.js.

const XP_JAR = 'ars_additions:xp_jar'

ServerEvents.recipes(event => {
  event.remove({ id: 'ars_additions:apparatus/xp_jar' })
  event.remove({ id: 'ars_additions:clear_xp_jar' })
})

// The jar only works from the hotbar, so keeping it out of player inventories
// is what makes it unusable. inventoryChanged covers anything that enters the
// inventory (pickup, crafting, taking it from a chest, backpack or corpse).
PlayerEvents.inventoryChanged(XP_JAR, event => {
  event.player.inventory.clear(XP_JAR)
})

// inventoryChanged does not report what was already there at login.
PlayerEvents.loggedIn(event => {
  event.player.inventory.clear(XP_JAR)
})

// Any opened menu: chests, barrels, ender chests, shulker boxes,
// Sophisticated backpacks and storage, and the player's own slots.
PlayerEvents.inventoryOpened(event => {
  event.inventoryContainer.slots.forEach(slot => {
    if (slot.item.id == XP_JAR) {
      slot.set('minecraft:air')
    }
  })
})

// Dropped jars, including ones already lying in chunks as they load.
EntityEvents.spawned('minecraft:item', event => {
  if (event.entity.item.id == XP_JAR) {
    event.cancel()
  }
})
