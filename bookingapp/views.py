from django.shortcuts import render, get_object_or_404
from .models import Apartment

def room_list(request):
    rooms = Apartment.objects.all()
    return render(request, 'bookingapp/room_list.html', {'rooms': rooms})

def room_detail(request, id):
    room = get_object_or_404(Apartment, id=id)
    return render(request, 'bookingapp/room_detail.html', {'room': room})