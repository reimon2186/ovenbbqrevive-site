// Coverage map on the contact page: a shaded circle of about 22 miles
// around the Knaphill base, with the main towns marked.
document.addEventListener('DOMContentLoaded', function () {
  var el = document.getElementById('coverage-map');
  if (!el || typeof L === 'undefined') return;
  var base = [51.3175, -0.6060];
  var map = L.map(el, { scrollWheelZoom: false, zoomControl: true, zoomSnap: 0.25 }).setView(base, 9);
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 14,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);
  var area = L.circle(base, {
    radius: 35000,
    color: '#fe5b26',
    weight: 2,
    fillColor: '#fe5b26',
    fillOpacity: 0.12
  }).addTo(map);
  map.fitBounds(area.getBounds(), { padding: [4, 4] });
  L.circleMarker(base, { radius: 8, color: '#ffffff', weight: 2, fillColor: '#fe5b26', fillOpacity: 1 })
    .addTo(map)
    .bindTooltip('Oven &amp; BBQ Revive, Knaphill', { permanent: true, direction: 'bottom', offset: [0, 8], className: 'coverage-base' });
  var towns = [
    ['Guildford', 51.2362, -0.5704, 'right'], ['Camberley', 51.3360, -0.7430, 'left'], ['Bracknell', 51.4136, -0.7505, 'left'],
    ['Ascot', 51.4084, -0.6707, 'right'], ['Staines', 51.4334, -0.5100, 'right'], ['Weybridge', 51.3717, -0.4573, 'left'],
    ['Epsom', 51.3360, -0.2670, 'right'], ['Leatherhead', 51.2969, -0.3290, 'right'], ['Reigate', 51.2370, -0.2056, 'right'],
    ['Godalming', 51.1857, -0.6116, 'right'], ['Farnham', 51.2149, -0.7990, 'left'], ['Farnborough', 51.2868, -0.7526, 'left'],
    ['Esher', 51.3696, -0.3657, 'right'], ['Wokingham', 51.4112, -0.8339, 'left'], ['Cranleigh', 51.1412, -0.4880, 'right'],
    ['Haslemere', 51.0890, -0.7120, 'right'], ['Horley', 51.1740, -0.1720, 'right']
  ];
  // On phones the map is narrow, so labels on the east edge point inwards.
  var narrow = el.clientWidth < 520;
  towns.forEach(function (t) {
    var dir = narrow && t[2] > -0.35 ? 'left' : t[3];
    L.circleMarker([t[1], t[2]], { radius: 4, color: '#333333', weight: 1, fillColor: '#333333', fillOpacity: 0.8 })
      .addTo(map)
      .bindTooltip(t[0], { permanent: true, direction: dir, offset: [dir === 'left' ? -6 : 6, 0], className: 'coverage-town' });
  });
});
