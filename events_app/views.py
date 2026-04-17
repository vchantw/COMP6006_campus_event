from django.forms import ValidationError
from django.shortcuts import HttpResponse, render, get_object_or_404
from .models import Category, Event         #making templates

def event_create(request):
    categories = Category.objects.all()
    if request.method == "POST":
        event = Event(                      #Event.objects.create
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            location=request.POST.get("location"),
            start_datetime=request.POST.get("start_datetime"),
            end_datetime=request.POST.get("end_datetime"),
            category_id=request.POST.get("category"),
            contact_name=request.POST.get("contact_name"),
            contact_email=request.POST.get("contact_email"),
            is_approved=False,
        )

        try:
            event.full_clean()                  # runs clean
            event.save()                        # only saves if validation passes
        except ValidationError as e:
            return HttpResponse(e.messages[0])  #ValidationError

        return HttpResponse("Your event has been submitted and is pending approval.")

    return render(request, 'event_create.html', {'categories': categories})


def event_list (request): 
    eventset = Event.objects.filter(is_approved=True)
    return render(request, 'event_list.html', {'events': eventset}) 

def event_detail (request, event_id):           #all event categories (read only)
    event = get_object_or_404(Event, id=event_id, is_approved=True)

    if event.is_approved != True:
        return error_500(request, None)
    
    return render(request, 'event_detail.html', {'event':event}) 

def category_list (request):
    category = Category.objects.all()
    return render(request, 'category_list.html', {'category':category}) 

def category_events (request, category_id):
    category = Category.objects.get(id = category_id)
    events = Event.objects.filter(category=category, is_approved=True)
    return render(request, 'category_events.html', {'category': category, 'events': events}) 

def error_404 (request, exception): 
    return HttpResponse('This event is not approved yet :+_+: ', status = 404)

def error_500 (request): #no exception
    return HttpResponse('Internal Server Error... so sad :(', status = 500)


