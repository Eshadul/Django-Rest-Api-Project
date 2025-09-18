# now we are doing function based view
from django.http import HttpResponse, JsonResponse

def home_page(request):

    print("home page requested")
    friends= ['Robin',
              'Rasel',
              'Sonjoy'
              ]
    return JsonResponse(friends,safe=False)          