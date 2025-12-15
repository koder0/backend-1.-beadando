from django.shortcuts import render, redirect
from .models import Szak, Felvetelizo
from django.http import HttpResponse
from datetime import datetime

# Create your views here.
def index(request):
    allSzak = Szak.objects.all().order_by("szakNev")
    allFelvetelizo = Felvetelizo.objects.all().order_by("nev")
    context = {"szak":allSzak,"felvetelizo":allFelvetelizo}
    return render(request,"index.html",context)

def feltoltes(request):
    if request.method=="POST":
        Fszak = request.POST["fszak"]
        Fnev = request.POST["fnev"]
        kivSzak = Szak.objects.get(pk=Fszak)
        FszulEv = request.POST["fszev"]
        Fpontszam = request.POST["fpont"]
        newFelvetelizo = Felvetelizo(nev = Fnev, szul_ev = FszulEv, pontszam = Fpontszam, szak = kivSzak)
        newFelvetelizo.save()
        return redirect("/feltoltes/")
    if request.method == "GET":
        jelenlegi_ev = datetime.now().year
        allSzak = Szak.objects.all().order_by("szakNev")
        allFelvetelizo = Felvetelizo.objects.all().order_by("nev")
        context = {"szak":allSzak,"felvetelizo":allFelvetelizo,"jelen_ev":jelenlegi_ev}
        return render(request,"feltoltes.html",context)
      
def torles(request,kivFelv):
    if request.method == "POST":
        currentTemp = Felvetelizo.objects.get(pk=kivFelv)
        currentTemp.delete()
        return redirect("/")
    else:
        return HttpResponse("Jogosulatlan hozzáférés a törléshez!",status=403)