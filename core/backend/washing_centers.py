from django.http import JsonResponse
from core.backend.database import washing_centers
from core.backend.calculate_distance import calculate_distance

#fetching lat lon and redius from front-end
def nearest_washing_centers(request):
    try:
        #get to the current location 
        user_lat = float(request.GET.get("lat", 'None'))
        user_lon = float(request.GET.get("lon", 'None'))
        #get the redius how much redius that user  to find 
        radius = float(request.GET.get("radius", 10))
        if not  user_lat and user_lon:
            return JsonResponse({'error': 'User location not detected please try again'})
    except:
        return JsonResponse({"error": "Invalid parameters"}, status=400)

    #list for storing result like list of washing senters 
    results = []
    
    #fetch all washing centers data in mongodb 
    try:
        washing_centers_data = washing_centers.find({}, {"_id": 0})
        #bulk_location = [ [i.get('lon'), i.get('lat')] for i in washing_centers.find({},{'_id':0, 'lat':1, 'lon':1})
    except Exception as e:
        JsonResponse({f"Error: {e}"},status=400)
        
    #(bulk_location)
    #temp = None
    
    #getting each dictinary from db collection
    for data in washing_centers_data:
        #calculate each washing center distrance from current location
        distance = round(calculate_distance(user_lat, user_lon, data.get('lat'), data.get('lon')), 2)
        #check if distrance is less than redius then assign result list
        
        if distance <= radius:
            d_copy = data.copy()
            d_copy["distance"] = distance
            results.append(d_copy)
            #bulk_locations.append([data.get('lon'), data.get('lat')])
                    
    #x = osrm_bulk_distance(user_lon,user_lat, bulk_locations)
    #temp = [ i['road_distance_km'] for i in x]

    #check if result list is not None then return false response to the front-end 
    if not results:
        return JsonResponse({"found": "Washing centers is not available in this area"})
    # sorting nearest washing centers and assign the topmost washing center 
    nearest = sorted(results, key=lambda x: x["distance"])[0]
    
    #assign all given redius washing centers   
    available_wash_centers = sorted(results, key=lambda x: x["distance"])
    
    #return json response to the front-end
    return JsonResponse({
        "found": True,
        "washing_center": nearest,
        'latitude':nearest.get('lat'),
        'longitude':nearest.get('lon'),
        'all_washing_centers_location':  available_wash_centers 
    })
