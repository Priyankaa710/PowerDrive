import requests

def count_ev_stations_on_route():
    user_lat = 20.027333
    user_lon = 73.841223
    
    dest_lat = 19.07
    dest_lon = 72.88

    osrm_url = (
        f"https://router.project-osrm.org/route/v1/driving/"
        f"{user_lon},{user_lat};{dest_lon},{dest_lat}"
        f"?overview=full&geometries=geojson"
    )

    res = requests.get(osrm_url, timeout=10)
    data = res.json()

    if "routes" not in data or not data["routes"]:
        print("No route found")
        return

    route_coords = data["routes"][0]["geometry"]["coordinates"]
    route_len = int(len(route_coords)-1)
    #4 part devide to the route list
    x = route_len // 4
    #four part in lat lon inside the 
    route_mid_index = [x*i for i in range(1,5)]
    
    distrance=int(round(data["routes"][0]["distance"] / 1000, 2))
    
    findkm = 100
    
    unique_stations = {}  # ID → station data
    
    api_key = "91d5eb78-6274-4045-9e0d-0be4cb9fb366"
    
    for  i in range(len(route_mid_index)):
       
        lat = route_coords[route_mid_index[i]][1]
        lon = route_coords[route_mid_index[i]][0]
        
        oc_url = (
            f"https://api.openchargemap.io/v3/poi/?output=json"
            f"&latitude={lat}&longitude={lon}"
            f"&distance={findkm}&distanceunit=KM"
            f"&maxresults=50&key={api_key}"
        )

        r = requests.get(oc_url)
        if r.status_code != 200:
            continue

        stations = r.json()
        if not stations:
            continue
        stations_list = []

        for s in stations:
            sid = s.get("ID")

            # already added stations check and avoid it 
            if sid and any(st["id"] == sid for st in stations_list):
                continue

            connections = s.get("Connections", [])
            first_conn = connections[0] if connections else {}

            station_data = {

                "id": sid,
                "name": s.get("AddressInfo", {}).get("Title", "N/A"),

                "address": (
                    s.get("AddressInfo", {}).get("AddressLine1", "N/A"),
                    s.get("AddressInfo", {}).get("Town", "N/A"),
                    s.get("AddressInfo", {}).get("Country", {}).get("Title", "N/A")
                ),

                "distance": s.get("AddressInfo", {}).get("Distance", "N/A"),
                "status": s.get("StatusType", {}).get("Title", "N/A"),
                "usagetype": s.get("UsageType", {}).get("Title", "N/A"),

                # 🔌 Charger details (correct path)
                "chargertype": first_conn.get("ConnectionType", {}).get("Title", "N/A"),
                #"fastcharger": first_conn.get("Level", {}).get("IsFastChargeCapable", "N/A"),
                "connectorquantity": first_conn.get("Quantity", "N/A"),
                #"currenttype": first_conn.get("CurrentType", {}).get("Title", "N/A"),
                "powerkw": first_conn.get("PowerKW", "N/A"),

                "latitude": s.get("AddressInfo", {}).get("Latitude"),
                "longitude": s.get("AddressInfo", {}).get("Longitude"),
            }

            stations_list.append(station_data)

    print('\n\n') 
    print(list(unique_stations.values()))
   
        
'''     
        
<!--charging stations summary-->
<!-- ================= EV STATIONS LIST (NEW – ONLY ADDITION) ================= -->
<div class="route-info-card mt-4">
  <h5 class="mb-3">
    <i class="fa-solid fa-charging-station me-2"></i>
    Charging Stations on Route
  </h5>

  <div id="stationsContainer">
    <p class="text-muted">No stations loaded</p>
  </div>
</div>

        
        
    const container=document.getElementById("stationsContainer");
        container.innerHTML="";

    const stations=data.ev_stations_data;
    if(!stations || Object.keys(stations).length===0){
      container.innerHTML="<p class='text-muted'>No charging stations found.</p>";
    }else{
      Object.values(stations).forEach(s=>{
        const div=document.createElement("div");
        div.className="station-card";
        div.innerHTML=`
          <div class="station-title">Name ${s.Name}</div>
          <div class="station-line">Address ${s.Address[0]}, ${s.Address[1]}, ${s.Address[2]}</div>
          
          <div class="station-line">Distance ${s.Distance}</div>
          <div class="station-line">Charger Type ${s.connection[0]['ConnectionType']['Level']['Comments']}</div>
          <div class="station-line">Fast Charger ${s.connection[0]['ConnectionType']['Level']['IsFastChargeCapable']}</div>
          <div class="station-line">Distance ${s.comments}</div>
          <div class="station-line">Status ${s.comments}</div>
          <div class="station-line">Usage Type: ${s.Usage} | Status: ${s.Status}</div>
          
          <div class="station-line">Connector Quantity ${s.comments}</div>
          <div class="station-line">Current Type ${s.comments}</div>
          <div class="station-line">Location Context ${s.comments}</div>
          <div class="station-line">Comments ${s.comments}</div>

        `;
        container.appendChild(div);
      });
    }
    
'''
count_ev_stations_on_route()

'''
def osrm_bulk_distance(user_lon, user_lat, locations):
    coords = [f"{user_lon},{user_lat}"]

    for l in locations:
        coords.append(f"{l[0]},{l[1]}")

    coord_str = ";".join(coords)

    url = (
        "https://router.project-osrm.org/table/v1/driving/"
        f"{coord_str}?sources=0"
    )

    res = requests.get(url, timeout=10).json()
   
    print("enter")
    distances = res["distances"][0]   # meters list

    for i, loc in enumerate(locations):
        loc["road_distance_km"] = (
            round(distances[i + 1] / 1000, 2)
            if distances[i + 1] is not None
            else None
        )
    print(locations)
    return locations

'''


'''washing center main function'''
