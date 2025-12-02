from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import eventForm
from .models import event
# Create your views here.
def home(request):
    return render(request, 'hypeHuub/home.html')
# Create your views here.
def createEvent(request):
    form = eventForm()

    if request.method == "POST":
        form = eventForm(request.POST) # gets the data from what the user has input
        if form.is_valid():
            form.save()
            return redirect("readEvent")
    context = {"form": form}
    return render(request, "hypeHuub/forms.html", context)

def readEvent(request):
     events= event.objects.all()
     context={"events": events}
     return render(request,"hypeHuub/event.html",context)

def event_detail(request, pk):
    Events = event.objects.get(id=pk)
    context={"events": Events}
    return render(request, 'hypeHuub/event_detail.html',context)

def updateEvent(request, pk):
    Events = event.objects.get(id = pk )
    form = eventForm(instance = event)

    if request.method == "POST":
        form = eventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect("readEvent")

    context = {"form": form}
    return render(request, "hypeHuub/forms.html", context)

def deleteEvent(request, pk):
    Events = event.objects.get(id = pk)

    if request.method == "POST":
        Events.delete()
        return redirect("readEvent")
    context ={"event":Events}
    return render(request, "hypeHuub/delete.html", context)

