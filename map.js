// Interactive diffusion map for Gallery 5.
(function () {
  const cssVar = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const COLORS = {
    hier: cssVar("--accent"), reloc: cssVar("--route-blue"), stim: cssVar("--route-green"),
    today: cssVar("--jade"), ink: cssVar("--text"), paper: cssVar("--bg"),
    land: cssVar("--bg"), landEdge: cssVar("--border"), sea: cssVar("--surface-alt"),
  };
  const TYPE_NAME = { hier: "Hierarchical diffusion", reloc: "Relocation diffusion", stim: "Stimulus diffusion" };

  const map = L.map("map", { scrollWheelZoom: false, minZoom: 1, zoomSnap: 0.25, maxBounds: [[-70, -60], [80, 330]] });
  map.attributionControl.addAttribution("Country outlines: Natural Earth");
  map.getContainer().style.background = COLORS.sea;
  const land = { color: COLORS.landEdge, weight: 0.8, fillColor: COLORS.land, fillOpacity: 1, interactive: false };
  L.geoJSON(window.WORLD, { style: land }).addTo(map);
  // Second copy shifted east so North America sits across the Pacific from Asia.
  L.geoJSON(window.WORLD, { style: land, coordsToLatLng: c => L.latLng(c[1], c[0] + 360) }).addTo(map);

  const EAST_ASIA = [[0, 96], [44, 130]];
  map.fitBounds(EAST_ASIA);

  const info = document.getElementById("info");
  function show(type, title, text) {
    info.innerHTML = `<span class="type">${type}</span><h5>${title}</h5><p>${text}</p>`;
  }

  // ---------- Present-day distribution (shaded) ----------
  const strong = { color: COLORS.today, weight: 0, fillColor: COLORS.today, fillOpacity: 0.32 };
  const light = { color: COLORS.today, weight: 0, fillColor: COLORS.today, fillOpacity: 0.16 };

  const eastChina = [[40.5, 124], [41.5, 117.5], [40.3, 111], [36, 104], [31, 102], [27, 100.5], [23, 101],
    [21.8, 106.5], [21.3, 109.7], [22.3, 113.6], [24.3, 118.3], [27.8, 121], [31, 122], [34.5, 120],
    [37.3, 122.5], [39.2, 121.4]];
  L.polygon(eastChina, strong).addTo(map)
    .on("click", () => show("Today", "Mainland China", "Taoist temples are active again in many provinces. Only a tiny share of adults call themselves Taoist believers, but many more take part in related practices (Pew Research Center, 2023)."));

  const areas = [
    { c: [23.7, 121.0], r: 170000, s: strong, t: "Taiwan", d: "About 24% of adults identify as Daoist (Pew Research Center, 2024, from a 2023 survey)." },
    { c: [22.35, 114.15], r: 45000, s: strong, t: "Hong Kong", d: "Taoist temples serve a large Cantonese-speaking population." },
    { c: [4.2, 101.6], r: 330000, s: strong, t: "Malaysia", d: "Chinese Malaysian communities, many descended from 1800s migrants from Fujian and Guangdong, keep Taoist temples." },
    { c: [1.35, 103.82], r: 40000, s: strong, t: "Singapore", d: "Taoism is one of the main religions of Chinese Singaporeans." },
    { c: [37.77, -122.42 + 360], r: 200000, s: light, t: "San Francisco area", d: "One of the oldest Chinese communities in North America, with temples dating to the Gold Rush era." },
    { c: [49.28, -123.12 + 360], r: 150000, s: light, t: "Vancouver", d: "Large Chinese Canadian community with Taoist temples." },
    { c: [40.71, -74.0 + 360], r: 180000, s: light, t: "New York", d: "Chinese neighborhoods in Manhattan, Queens, and Brooklyn include small Taoist temples." },
    { c: [51.5, -0.12], r: 150000, s: light, t: "London", d: "Small Taoist groups and many tai chi schools." },
    { c: [-33.87, 151.2], r: 180000, s: light, t: "Sydney", d: "Chinese Australian communities with Taoist and folk temples." },
  ];
  areas.forEach(a => L.circle(a.c, Object.assign({ radius: a.r }, a.s)).addTo(map)
    .on("click", () => show("Today", a.t, a.d)));

  // ---------- Historical routes (dashed arrows) ----------
  function curve(a, b, bend) {
    const pts = [];
    const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
    const dx = b[1] - a[1], dy = b[0] - a[0];
    const cx = mx - dx * bend, cy = my + dy * bend;
    for (let i = 0; i <= 40; i++) {
      const t = i / 40;
      pts.push([(1 - t) * (1 - t) * a[0] + 2 * (1 - t) * t * cx + t * t * b[0],
                (1 - t) * (1 - t) * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]]);
    }
    return pts;
  }

  const arrowLayers = [];
  function arrowhead(pts, color) {
    const p1 = map.project(pts[pts.length - 3], 5), p2 = map.project(pts[pts.length - 1], 5);
    const ang = Math.atan2(p2.y - p1.y, p2.x - p1.x) * 180 / Math.PI;
    const icon = L.divIcon({
      className: "arrowhead",
      html: `<svg width="18" height="18" viewBox="-9 -9 18 18" style="transform:rotate(${ang}deg);overflow:visible"><path d="M-7,-6 L7,0 L-7,6 Z" fill="${color}"/></svg>`,
      iconSize: [18, 18], iconAnchor: [9, 9],
    });
    return L.marker(pts[pts.length - 1], { icon, interactive: false, keyboard: false });
  }

  const routes = [
    { k: "hier", a: [34.26, 108.94], b: [39.03, 125.75], bend: 0.18, label: "600s",
      t: "Tang court to Korea, 600s", d: "The Tang emperors, who claimed Laozi as an ancestor, sent Taoist priests and texts to the Korean kingdom of Goguryeo. Ideas moved from ruler to ruler before reaching ordinary people." },
    { k: "hier", a: [39.9, 116.4], b: [32.4, 111.0], bend: 0.15, label: "1400s",
      t: "Ming emperor funds Wudang, 1400s", d: "Emperor Yongle paid for a huge temple complex in the Wudang Mountains. Imperial support turned a mountain retreat into a national pilgrimage site." },
    { k: "reloc", a: [24.9, 118.6], b: [23.0, 120.2], bend: -0.25, label: "1600s–1800s",
      t: "Fujian to Taiwan, 1600s–1800s", d: "Settlers from Fujian crossed the Taiwan Strait and brought their temple gods and the Hokkien language with them." },
    { k: "reloc", a: [24.9, 118.6], b: [5.42, 100.33], bend: 0.12, label: "1800s",
      t: "Fujian to Malaysia, 1800s", d: "Migrants from Fujian settled in Penang and other port towns and built temples in their new neighborhoods." },
    { k: "reloc", a: [23.13, 113.26], b: [1.29, 103.85], bend: 0.1, label: "1800s",
      t: "Guangdong to Singapore, 1800s", d: "Cantonese and other southern Chinese migrants carried Taoist and folk temple traditions to Singapore." },
    { k: "reloc", a: [23.13, 113.26], b: [37.77, -122.42 + 360], bend: -0.12, label: "1850s",
      t: "Guangdong to California, 1850s", d: "Chinese workers who came during the Gold Rush built some of the first Chinese temples in North America." },
    { k: "stim", a: [34.26, 108.94], b: [51.5, -0.12], bend: -0.12, label: "1800s–today",
      t: "Translations to Europe, 1800s–today", d: "Western scholars translated the Daodejing, and tai chi later spread through classes. People adopted the ideas without becoming Taoists." },
  ];

  routes.forEach(r => {
    const pts = curve(r.a, r.b, r.bend);
    const line = L.polyline(pts, { color: COLORS[r.k], weight: 3, dashArray: "7 6", opacity: 0.95 }).addTo(map);
    // Wider invisible line makes the route easier to click.
    L.polyline(pts, { color: COLORS.ink, weight: 14, opacity: 0 }).addTo(map)
      .on("click", () => show(TYPE_NAME[r.k], r.t, r.d));
    arrowhead(pts, COLORS[r.k]).addTo(map);
    line.bindTooltip(r.label, { permanent: true, direction: "center", className: "route-label" });
  });

  // ---------- Places ----------
  const places = [
    { c: [33.86, 115.49], hearth: true, n: "Luyi, Henan", dir: "right",
      t: "Hearth: Central Plain, China", d: "Tradition places Laozi's birth here, in the old state of Chu, around the 500s BCE. Scholars date the Daodejing to around the 300s BCE." },
    { c: [30.6, 103.5], hearth: true, n: "Sichuan", dir: "left",
      t: "Second hearth: Sichuan, 142 CE", d: "Zhang Daoling founded the Way of the Celestial Masters here, the start of Taoism as an organized religion with priests and rituals." },
    { c: [34.26, 108.94], n: "Chang'an (Xi'an)", dir: "top",
      t: "Chang'an, Tang capital", d: "The Tang emperors (618–907) claimed Laozi as an ancestor and spread Taoism from their capital." },
    { c: [32.4, 111.0], n: "Wudang Mountains", dir: "bottom",
      t: "Wudang Mountains, Hubei", d: "A UNESCO World Heritage Site since 1994. Its temples are spread among peaks and ravines. See Gallery 3." },
    { c: [39.9, 116.34], n: "Beijing", dir: "right",
      t: "White Cloud Temple, Beijing", d: "Headquarters of the Quanzhen branch. It closed after 1949 and later reopened. See Gallery 6." },
    { c: [28.11, 117.03], n: "Longhu Mountain", dir: "left",
      t: "Longhu Mountain, Jiangxi", d: "The traditional home of the Celestial Masters and the Zhengyi branch." },
    { c: [39.03, 125.75], n: "Pyongyang", dir: "right",
      t: "Goguryeo kingdom, Korea", d: "Received Taoist priests and texts from the Tang court in the 600s." },
    { c: [25.06, 121.53], n: "Taipei", dir: "right",
      t: "Xingtian Temple, Taipei", d: "A busy city temple that ended incense burning in 2014 to cut air pollution. See the Case Studies page." },
    { c: [5.42, 100.33], n: "Penang", dir: "left",
      t: "Penang, Malaysia", d: "A port where 1800s Hokkien migrants built temples." },
    { c: [1.29, 103.85], n: "Singapore", dir: "right",
      t: "Singapore", d: "A major center of Taoist practice in Southeast Asia." },
  ];

  places.forEach(p => {
    const m = L.circleMarker(p.c, {
      radius: p.hearth ? 8 : 6,
      color: p.hearth ? COLORS.hier : COLORS.ink,
      weight: 2,
      fillColor: p.hearth ? COLORS.hier : COLORS.paper,
      fillOpacity: 1,
    }).addTo(map);
    m.bindTooltip(p.n, { permanent: true, direction: p.dir, offset: { left: [-8, 0], right: [8, 0], top: [0, -6], bottom: [0, 6] }[p.dir], className: "place-label" });
    m.on("click", () => show(p.hearth ? "Hearth" : "Site", p.t, p.d));
  });

  // ---------- View buttons ----------
  const ViewControl = L.Control.extend({
    options: { position: "topright" },
    onAdd() {
      const div = L.DomUtil.create("div", "leaflet-bar view-toggle");
      div.innerHTML =
        '<a href="#" role="button" data-v="asia">East Asia</a>' +
        '<a href="#" role="button" data-v="world">World</a>';
      L.DomEvent.disableClickPropagation(div);
      div.addEventListener("click", e => {
        e.preventDefault();
        const v = e.target.dataset.v;
        if (v === "asia") map.fitBounds(EAST_ASIA);
        if (v === "world") map.fitBounds([[-40, -15], [62, 295]]);
      });
      return div;
    },
  });
  map.addControl(new ViewControl());

  // Hide crowded labels when zoomed far out.
  const setLabels = () => map.getContainer().classList.toggle("far", map.getZoom() < 3);
  map.on("zoomend", setLabels);
  setLabels();
})();
