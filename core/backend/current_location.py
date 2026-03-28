# receive current location
from django.views.decorators.csrf import csrf_exempt
import json
from django.http import JsonResponse

@csrf_exempt
def receive_location(request):
    if request.method == "POST":
        data = json.loads(request.body)
        request.session.pop("user_lat", None)
        request.session.pop("user_lon", None)
        
        request.session["user_lat"] = float(data.get("lat"))
        request.session["user_lon"] = float(data.get("lng"))
        
        
        request.session.modified = True
        
        return JsonResponse({"status": "ok"})
    
    return JsonResponse({"error": "invalid method"}, status=405)
