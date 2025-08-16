from django.http import JsonResponse

def login(request):
    return JsonResponse({"msg": "This is login page"})
