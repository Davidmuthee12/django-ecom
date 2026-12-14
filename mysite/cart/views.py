from django.http import JsonResponse
from django.shortcuts import render


# Create your views here.
def cart_add(request):
    print("Add to cart button clicked")
    return JsonResponse({"message": "Add to cart button clicked"})
