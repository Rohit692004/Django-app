from django.http import JsonResponse
from django.shortcuts import render
from flagsmith import Flagsmith

# flagsmith is used for feature flags management


def index(request):
    return render(request, 'home/index.html')


def health(request):
    return JsonResponse({"status": "healthy"})

