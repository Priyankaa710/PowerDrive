from django.http import JsonResponse
from core.backend.database import ev_stores_collection
from core.backend.calculate_distance import calculate_distance

#fetching lat lon and redius from front-end
def nearest_ev_stores(request):
    try:
        user_lat = float(request.GET.get("lat", 10))
        user_lon = float(request.GET.get("lon", 10))
        
        radius = float(request.GET.get("radius", 10))
        brand = request.GET.get("brand")
    except:
        return JsonResponse({"error": "Invalid parameters"}, status=400)
    
    #list for storing result like list of washing senters 
    results = []
    
    #fetch all  ev-stores related to the brand data in mongodb 
    try:
        ev_stores_info = ev_stores_collection.find({'brand':brand}, {"_id": 0})
        #bulk_location = [ [i.get('lon'), i.get('lat')] for i in washing_centers.find({},{'_id':0, 'lat':1, 'lon':1})]    
    except Exception as e:
        JsonResponse({f"Error: {e}"},status=400)
    
    #print(bulk_location)
    #temp = None
    
    #getting each dictinary from db collection
    for data in ev_stores_info:
        distance = round(calculate_distance(user_lat, user_lon, data.get('lat'), data.get('lon')), 2)
        if distance <= radius:
            d_copy = data.copy()
            d_copy["distance"] = distance
            results.append(d_copy)
            #bulk_locations.append([data.get('lon'), data.get('lat')])
            
            
    #x = osrm_bulk_distance(user_lon,user_lat, bulk_locations)
    #temp = [ i['road_distance_km'] for i in x]
    
    #check if result list is not None then return false response to the front-end 
    if not results:
        return JsonResponse({"found": False})

    #sorting nearest ev-stores and assign the topmost ev-stores in the nearest variable  
    nearest = sorted(results, key=lambda x: x["distance"])[0]
    #assign all given redius ev-stores   
    user_needed_stores_data = sorted(results, key=lambda x: x["distance"])
    #return json response to the front-end 
    return JsonResponse({
        "found": True,
        "nearest_ev_store": nearest,
        'latitude':nearest.get('lat'),
        'longitude':nearest.get('lon'),
        'all_stores_data':  user_needed_stores_data 
    })
