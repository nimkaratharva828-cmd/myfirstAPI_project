from django.shortcuts import render
# import json  ----These two commands is for commented code
# from django.http import JsonResponse     ----These two commands is for commented code
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
data = [ {"Roll":1,"name":"Jay"},
         {"Roll":4,"name":"Pavan"},
        
]

# import json  ----These two commands is for commented code
# from django.http import JsonResponse     ----These two commands is for commented code
# Simple API in Django
# def get_one_student(request):
#     # json_data = json.dumps(data)
#     json_data= {"data":data}
#     return JsonResponse(json_data)


@api_view(["GET","POST","PUt","DELETE"])
def get_student(request):
    return Response(data, status=status.HTTP_200_OK)         