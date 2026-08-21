import code

from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.http import JsonResponse
from .models import LiveVehicle
from .models import FixedTransitStop, RouteSchedule

def home(request):
    return render(request, 'testApp/home.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(
        request,
        'testApp/register.html',
        {'form': form}
    )


@login_required
def profile(request):
    return render(request, 'testApp/profile.html')

def about(request):
    return render(request, 'testApp/about.html')

def livetransit(request):
    return render(request, 'testApp/live-transit.html')

#for the live-transit webpage

def livetransit(request):
    # renders template containing navigation and layout styles
    return render(request, 'testApp/live-transit.html')

# Endpoint delivering real-time vehicle JSON coordinates to the Javascript layer
def live_transit_api(request):
    # a try/except wrap so the app doesn't crash if the database models are empty 
    try:
        vehicles = LiveVehicle.objects.select_related('transit_option').all()
        data = []
        for v in vehicles:
            data.append({
                "id": v.vehicle_number,
                "type": v.transit_option.icon_type,
                "name": v.transit_option.name,
                "lat": v.latitude,
                "lng": v.longitude,
                "heading": v.heading,
                "status": v.status_message,
                "updated_at": v.last_updated.strftime("%H:%M:%S")
            })
        return JsonResponse({"vehicles": data})
    except Exception as e:
        # Fallback empty list if migration tables aren't completely populated
        return JsonResponse({"vehicles": []})

def campus_stops_api(request):
    stops = FixedTransitStop.objects.all()
    data = []
    
    for s in stops:
        data.append({
            "name": s.name,
            "type": s.transit_type,
            "lat": s.latitude,
            "lng": s.longitude,
            "info": s.schedule_description
        })
        
    return JsonResponse({"stops": data})


def transit_schedules_api(request):
    schedules = {}

    route_schedules = RouteSchedule.objects.select_related('stop__route').order_by(
        'stop__route__route_name', 'stop__stop_order', 'day_of_week', 'departure_time'
    )

    for schedule in route_schedules:
        route_name = schedule.stop.route.route_name.lower()
        if 'volt' in route_name:
            schedule_type = 'volt'
        elif 'vaquero' in route_name:
            schedule_type = 'vaquero'
        elif 'orange' in route_name:
            schedule_type = 'orange'
        else:
            continue

        schedules.setdefault(schedule_type, []).append({
            "route": schedule.stop.route.route_name,
            "stop": schedule.stop.stop_name,
            "day": schedule.day_of_week,
            "departure": schedule.departure_time.strftime('%H:%M'),
        })

    return JsonResponse({"schedules": schedules})



