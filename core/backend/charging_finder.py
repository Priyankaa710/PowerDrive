from django.http import JsonResponse
import requests
from core.backend.city_lat_lon import geocode_city
from concurrent.futures import ThreadPoolExecutor
findkm = 100  
api_key = "91d5eb78-6274-4045-9e0d-0be4cb9fb366"
def fetch_data(lat_lon):
    lat, lon = lat_lon
    global api_key
    url = (
        f"https://api.openchargemap.io/v3/poi/?output=json"
        f"&latitude={lat}"
        f"&longitude={lon}"
        f"&distance={findkm}"
        f"&distanceunit=KM"
        f"&maxresults=50"
        f"&key={api_key}"
    )
    response = requests.get(url)
    return (lat, lon, response.json())

    

def count_ev_stations_on_route(geometry_cords):
    
    osrm_url = geometry_cords
    res = requests.get(osrm_url, timeout=20)
    data = res.json()

    if "routes" not in data or not data["routes"]:
        return JsonResponse({"error":"route not found"})

    route_coords = data["routes"][0]["geometry"]["coordinates"]
    route_len = int(len(route_coords)-1)
    #4 part devide to the route list
    x = route_len // 4
    #four part in lat lon inside the 
    route_mid_index = [x*i for i in range(1,5)]
    
    findkm = 100
    
    unique_stations = {}  # ID  station data
    
    stations_geometry = []
    
    for  i in range(len(route_mid_index)):
        lat = route_coords[route_mid_index[i]][1]
        lon = route_coords[route_mid_index[i]][0]
        stations_geometry.append((lat, lon))
        
    # Run all calls in parallel
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(fetch_data, stations_geometry))
        
    #GET /api/location?lat=19.07&lon=72.87&lat=18.52&lon=73.85
    '''oc_url = (
            f"https://api.openchargemap.io/v3/poi/?output=json"
            f"&latitude={stations_geometry[0][0]}&longitude={stations_geometry[0][1]}&latitude={stations_geometry[1][0]}&longitude={stations_geometry[1][1]}&latitude={stations_geometry[2][0]}&longitude={stations_geometry[2][1]}&latitude={stations_geometry[3][0]}&longitude={stations_geometry[3][1]}"
            f"&distance={findkm}&distanceunit=KM"
            f"&maxresults=50&key={api_key}"
        )'''
    
    
    #if results.status_code != 200:
     #   return JsonResponse({"error":"Something went wrong"})
    
    #stations = r.json()
    #if not stations:
     #   return JsonResponse({"error":"No entermediate stations are available in this route"})
    #print(stations)
    for lat, lon, stations in results:
        for s in stations:

            sid = s.get("ID")
            if not sid:
                continue

            if sid not in unique_stations:

                address_info = s.get("AddressInfo", {})
                usage_info = s.get("UsageType", {})
                status_info = s.get("StatusType", {})
                operator_info = s.get("OperatorInfo", {})
                connections = s.get("Connections", [])

                clean_connections = []
                for c in connections:
                    clean_connections.append({
                        "ConnectionType": c.get("ConnectionType", {}).get("Title"),
                        "PowerKW": c.get("PowerKW"),
                        "Quantity": c.get("Quantity")
                    })

                unique_stations[sid] = {
                    "ID": sid,
                    "Name": address_info.get("Title", "N/A"),
                    "Address": {
                        "Town": address_info.get("Town", "N/A"),
                        "State": address_info.get("StateOrProvince", "N/A"),
                        "Country": address_info.get("Country", {}).get("Title", "N/A"),
                        "Postcode": address_info.get("Postcode", "N/A"),
                    },
                    "Latitude": address_info.get("Latitude"),
                    "Longitude": address_info.get("Longitude"),
                    "Usage": usage_info.get("Title", "N/A"),
                    "Status": status_info.get("Title", "N/A"),
                    "Operator": operator_info.get("Title", "N/A"),
                    "Distance": address_info.get("Distance", "N/A"),
                    "Comments": s.get("GeneralComments", "No comments available."),
                    "Connections": clean_connections
                }
    return unique_stations

#routing api's for charging stations 
def route_api(request):
    user_lat = request.session.get("user_lat")
    user_lon = request.session.get("user_lon")
    
    destination_city = request.session.get("user_destination")
    #validation
    if not user_lat or not user_lon:
        return JsonResponse({"error": "User location not detected"}, status=400)

    if not destination_city:
        return JsonResponse({"error": "Destination missing"}, status=400)

    # Geocode destination city (for future use / validation)
    dest_coords = geocode_city(destination_city)
    
    if not dest_coords:
        return JsonResponse({"error": "Invalid destination city"}, status=400)
    
    
    # Call OSRM (server-side routing)
    osrm_url = (
        f"https://router.project-osrm.org/route/v1/driving/"
        f"{user_lon},{user_lat};{dest_coords[1]},{dest_coords[0]}"
        f"?overview=full&geometries=geojson"
    )
    r = requests.get(osrm_url)
    if r.status_code != 200:
        return JsonResponse({"error":"Something went wrong"})
    
    ev_stations_data = count_ev_stations_on_route(osrm_url)
    # connection list
    ev_data = list(ev_stations_data.values())
    try:
        res = requests.get(osrm_url, timeout=10)
        data = res.json()
        route = data["routes"][0]
        return JsonResponse({
            "geometry": route["geometry"],
            "distance_km": round(route["distance"] / 1000, 2),
            "duration_min": round(route["duration"] / 60, 2),
            "destination_cords":dest_coords,
            "destination_name":dest_coords[2],
            "ev_stations_data":ev_data
        })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

