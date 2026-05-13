from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from properties.models import Property


@login_required
def dashboard(request):

    properties = Property.objects.filter(
        owner=request.user
    )

    context = {
        'properties': properties
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )