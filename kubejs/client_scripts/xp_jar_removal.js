// Hide the removed Jar of Miner's Wisdom from JEI.
// See kubejs/server_scripts/xp_jar_removal.js.

RecipeViewerEvents.removeEntriesCompletely('item', event => {
  event.remove('ars_additions:xp_jar')
})
