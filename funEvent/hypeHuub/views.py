from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import eventForm
from .models import event

def home(request):
    return render(request, 'hypeHuub/home.html')

def createEvent(request):
    form = eventForm()

    if request.method == "POST":
        form = eventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("readEvent")
    context = {"form": form}
    return render(request, "hypeHuub/forms.html", context)

def readEvent(request):
     Events= event.objects.all()
     context={"events": Events}
     return render(request,"hypeHuub/event.html",context)

def event_detail(request, pk):
    Events = event.objects.get(id=pk)
    context={"events": Events}
    return render(request, 'hypeHuub/event_detail.html',context)

def updateEvent(request, pk):

    evt = event.objects.get(id = pk )
    form = eventForm(instance = evt)

    if request.method == "POST":
        form = eventForm(request.POST, instance= evt)
        if form.is_valid():
            form.save()
            return redirect("readEvent")

    context = {"form": form}
    return render(request, "hypeHuub/forms.html", context)

def deleteEvent(request, pk):
    evt = event.objects.get(id = pk)

    if request.method == "POST":
        evt.delete()
        return redirect("readEvent")
    context ={"event":evt}
    return render(request, "hypeHuub/delete.html", context)

