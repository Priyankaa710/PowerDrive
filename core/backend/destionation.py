from django.views.decorators.csrf import csrf_exempt
import json
from django.http import JsonResponse

# getting user destination name and stored into the session
@csrf_exempt
def getdestination(request):
    if request.method == "POST":
        data = json.loads(request.body)
        request.session["user_destination"] = data.get("user_destination")
        return JsonResponse({"status": "ok"})
    
    return JsonResponse({"error": "invalid method"}, status=405)
