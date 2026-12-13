// Hide the removed Jar of Miner's Wisdom from the creative menu.
// See kubejs/server_scripts/xp_jar_removal.js.

StartupEvents.modifyCreativeTab('ars_additions:general', event => {
  event.remove('ars_additions:xp_jar')
})
