// Hexerei's wooden chests lack c:chests/wooden, which Sophisticated Storage
// needs to upgrade them.

const HEXEREI_CHESTS = ['hexerei:mahogany_chest', 'hexerei:willow_chest', 'hexerei:witch_hazel_chest']

ServerEvents.tags('item', event => {
  event.add('c:chests/wooden', HEXEREI_CHESTS)
})

ServerEvents.tags('block', event => {
  event.add('c:chests/wooden', HEXEREI_CHESTS)
})
