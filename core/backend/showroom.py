from django.http import JsonResponse
from core.backend.database import ev_car_showroom
from core.backend.calculate_distance import calculate_distance
#for showroom centers function
def nearest_showroom(request):
    try:
        user_lat = float(request.GET.get("lat"))
        user_lon = float(request.GET.get("lon"))
        
        brand = request.GET.get("brand", "All Brands")
        
        radius = float(request.GET.get("radius", 50))
        
        
    except:
        return JsonResponse({"error": "Invalid parameters"}, status=400)

    results = []
    
    #fetch data in mongodb
    try:
        if brand != 'All Brands':
            ev_stores_info = ev_car_showroom.find(
                {"brand": brand},
                {"_id": 0, "name": 1, "location": 1,"brand":1,"address":1,"opens":1, "close":1, "phone":1}
            )
        else:
            ev_stores_info = ev_car_showroom.find({})
    except Exception as e:
        JsonResponse({f"Error: {e}"},status=400)
        
    for data in ev_stores_info:
        #print('lattitude: ',user_lat,' lon: ', user_lon)
        distance = round(calculate_distance(user_lat, user_lon, data['location'][0], data['location'][1]), 2)
        if data["brand"] == brand and distance <= radius:
            d_copy = data.copy()
            d_copy["distance"] = distance
            results.append(d_copy)
            
        if brand == "All Brands" and distance <= radius:
            d_copy = data.copy()
            d_copy["distance"] = distance
            results.append(d_copy)
            
    if not results:
        return JsonResponse({"found": False})

    # sorting nearest stations only 
    nearest = sorted(results, key=lambda x: x["distance"])[0]
    print(nearest)
    user_needed_showroom_data = sorted(results, key=lambda x: x["distance"])
    print('\n\n',user_needed_showroom_data)
    return JsonResponse({
        "found": True,
        "showroom": nearest,
        'latitude':nearest.get('location')[0],
        'longitude':nearest.get('location')[1],
        
        'all_ev_showroom_location':  user_needed_showroom_data 
    })
