import requests
#convert the city name into the lat, lon   
def geocode_city(city):
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": city,
        "format": "json",
        "limit": 1
    }
    headers = {"User-Agent": "PowerDrive-App"}

    res = requests.get(url, params=params, headers=headers, timeout=10)
    data = res.json()
    
    if not data:
        return None

    #retrurn lat , lon and perticular lat lon name 
    return float(data[0]["lat"]), float(data[0]["lon"]), data[0]['display_name']
