// Coverage map on the contact page: a shaded circle of about 18 miles
// around the Knaphill base, with the main towns marked.
document.addEventListener('DOMContentLoaded', function () {
  var el = document.getElementById('coverage-map');
  if (!el || typeof L === 'undefined') return;
  var base = [51.3175, -0.6060];
  var map = L.map(el, { scrollWheelZoom: false, zoomControl: true }).setView(base, 9);
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 14,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);
  var area = L.circle(base, {
    radius: 29000,
    color: '#fe5b26',
    weight: 2,
    fillColor: '#fe5b26',
    fillOpacity: 0.12
  }).addTo(map);
  map.fitBounds(area.getBounds(), { padding: [10, 10] });
  L.circleMarker(base, { radius: 8, color: '#ffffff', weight: 2, fillColor: '#fe5b26', fillOpacity: 1 })
    .addTo(map)
    .bindTooltip('Oven &amp; BBQ Revive, Knaphill', { permanent: true, direction: 'top', offset: [0, -8], className: 'coverage-base' });
  var towns = [
    ['Guildford', 51.2362, -0.5704], ['Camberley', 51.3360, -0.7430], ['Bracknell', 51.4136, -0.7505],
    ['Ascot', 51.4084, -0.6707], ['Staines', 51.4334, -0.5100], ['Weybridge', 51.3717, -0.4573],
    ['Epsom', 51.3360, -0.2670], ['Leatherhead', 51.2969, -0.3290], ['Reigate', 51.2370, -0.2056],
    ['Godalming', 51.1857, -0.6116], ['Farnham', 51.2149, -0.7990], ['Farnborough', 51.2868, -0.7526],
    ['Esher', 51.3696, -0.3657]
  ];
  towns.forEach(function (t) {
    L.circleMarker([t[1], t[2]], { radius: 4, color: '#333333', weight: 1, fillColor: '#333333', fillOpacity: 0.8 })
      .addTo(map)
      .bindTooltip(t[0], { permanent: true, direction: 'right', offset: [6, 0], className: 'coverage-town' });
  });
});
