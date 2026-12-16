// The tour of "Regime Change by Five Powers": one step per control, in the
// order a reader meets them. Engine: tour.js, the same file in every GIS for
// Equity app. Steps set their own scene through window.APP, so Back and Next
// work in any order.
(function(){
'use strict';

var STEPS = [
  {at:'#map', say:'Each bar rises from a country that one of five powers (the US, USSR/Russia, Britain, France, Germany) tried to overthrow. This is 1954.',
    act:function(){ APP.reset(); APP.view('globe'); APP.year(1954); }},
  {at:'#map', say:'A red edge marks a case under way that year; death tolls of recent cases float above them and fade as the years pass.'},
  {at:'#powers', say:'Switch between the globe and a flat map, between bar heights by attempts or by deaths, and between comparing powers and following one. Tap a power to show or hide it.'},
  {at:'#play', say:'Play runs year by year, 1890 to 2026. While it plays, the right panel lists every attempt as it begins, the deadliest of the year on top.'},
  {at:'#speed', say:'Change the speed: 1, 2, 4 or half speed.'},
  {at:'#slider', say:'Drag to any year.'},
  {at:'#chart', say:'Attempts under way each year, by power (above), and deaths per year (below). Click a year to go there.'},
  {at:'#info', say:'Click a country for every attempt against it so far: who, how, the toll and the source. Cases under way this year are marked; ended ones fade. Click again, or the open map, to let go. Here, Guatemala.',
    act:function(){ APP.year(1954); APP.country('Guatemala'); }},
  {at:'#tally', say:'Running totals: killed in the attempts, killed under the regimes they installed, the scoreboard by power, and the deadliest cases and targets.'},
  {at:'#key', say:'The legend is also the layer list: switch layers off, or tap a category to hide it.'},
  {at:'#fCase', say:'All cases, only those in Kinzer\'s Overthrow or Weiner\'s New York Times list, or documented cases only.'},
  {at:'#aboutBtn', say:'Where the cases and tolls come from, and what counts as an attempt.',
    act:function(){ APP.reset(); }}
];

function start(){ Tour.start(STEPS, {seen:'regime-tour-seen', done:function(){ APP.reset(); }}); }
document.getElementById('tourBtn').addEventListener('click', start);
})();
