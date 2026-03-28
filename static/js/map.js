
let map = L.map('map').setView([20.0253, 73.8567], 13);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

navigator.geolocation.getCurrentPosition(pos => {
  let userLat = pos.coords.latitude;
  let userLon = pos.coords.longitude;

  L.marker([userLat, userLon]).addTo(map).bindPopup("You");

  fetch("/api/stations/")
    .then(res => res.json())
    .then(stations => {
      stations.forEach(st => {
        let m = L.marker([st.lat, st.lon]).addTo(map);
        m.bindPopup(st.name);

        m.on("click", () => {

          fetch(`/api/route/?lat1=${userLat}&lon1=${userLon}&lat2=${st.lat}&lon2=${st.lon}`)
            .then(res => res.json())
            .then(data => {

              // remove old routes
              map.eachLayer(layer => {
                if (layer instanceof L.Polyline) {
                  map.removeLayer(layer);
                }
              });

              let steps = data.routes[0].legs[0].steps;

              //  draw route step by step
              steps.forEach(step => {
                let coords = step.geometry.coordinates.map(c => [c[1], c[0]]);
                L.polyline(coords, {
                  color: "blue",
                  weight: 5
                }).addTo(map);
              });

            });
        });
      });
    });
});

