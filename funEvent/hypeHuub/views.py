from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import eventForm
from .models import Event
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
     Events= Event.objects.all()
     context={"events": Events}
     return render(request,"hypeHuub/events.html",context)

def event_detail(request, pk):
    Events = Event.objects.get(id=pk)
    context={"events": Events}
    return render(request, 'hypeHuub/_detail.html',context)

def updateShoe(request, pk):

    event = Event.objects.get(id = pk )
    form = eventForm(instance = Event)

    if request.method == "POST":
        form = eventForm(request.POST, instance= Event)
        if form.is_valid():
            form.save()
            return redirect("readEvent")

    context = {"form": form}
    return render(request, "hypeHuub/forms.html", context)

def deleteShoe(request, pk):
    shoe = Event.objects.get(id = pk)

    if request.method == "POST":
        shoe.delete()
        return redirect("readShoe")
    context ={"shoes":shoe}
    return render(request, "hypeHuub/delete.html", context)

