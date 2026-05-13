from django.shortcuts import render, redirect, get_object_or_404
from .models import Property, Subscription
from .forms import PropertyForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required


def landing_page(request):

    return render(request, 'index.html')


def home(request):

    properties = Property.objects.all().order_by('-created_at')

    context = {
        'properties': properties
    }

    return render(request, 'properties/home.html', context)


def property_detail(request, id):

    property = get_object_or_404(Property, id=id)

    context = {
        'property': property
    }

    return render(request, 'properties/property_detail.html', context)


@login_required
def create_property(request):

    if request.user.role != 'member':

        return redirect('home')

    

    if request.method == 'POST':

        form = PropertyForm(request.POST, request.FILES)

        if form.is_valid():

            property = form.save(commit=False)

            property.owner = request.user

            property.save()

            return redirect('home')

    else:

        form = PropertyForm()

    context = {
        'form': form
    }

    return render(
        request,
        'properties/create_property.html',
        context
    )
@login_required
def delete_property(request, id):

    property = get_object_or_404(Property, id=id)

    if request.user == property.owner or request.user.is_superuser:

        property.delete()

    return redirect('home')