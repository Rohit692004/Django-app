import os
from django.http import JsonResponse
from django.shortcuts import render
from flagsmith import Flagsmith

# flagsmith is used for feature flags management
flagsmith_env_key = os.getenv("FLAGSMITH_ENVIRONMENT_KEY", "")
flagsmith_client = Flagsmith(environment_key=flagsmith_env_key) if flagsmith_env_key else None


def index(request):
    return render(request, 'home/index.html')


def health(request):
    return JsonResponse({"status": "healthy"})

