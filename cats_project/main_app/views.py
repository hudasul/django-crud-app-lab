from django.shortcuts import render, redirect
from .models import Cat, Vet
from .forms import CatForm, VetForm
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import FormView

# Create your views here.

def home(request):
    return render(request, 'home.html')

def allCats(request):
    cats = Cat.objects.all()
    return render(request, 'cats/all_cats.html', {'cats':cats})

def cat_details(request, pk):
    found_cat = Cat.objects.get(pk=pk)
    return render(request,'cats/cat_details.html', {'found_cat': found_cat})

def create_cat(request):
    if request.method == "POST":
        form = CatForm(request.POST)
        if form.is_valid():
            cat = form.save()
            return redirect("cat_details", pk=cat.pk)
    else:
        form = CatForm()
    return render(request, "cats/cat_form.html", {"form": form})


def cat_update(request, pk):
    cat = Cat.objects.get(pk=pk)
    if request.method == "POST":
        form = CatForm(request.POST, instance=cat)
        if form.is_valid():
            cat = form.save()
            return redirect("cat_details", pk=cat.pk)
    else:
        form = CatForm(instance=cat)
    return render(request, "cats/cat_form.html", {"form": form})

def cat_delete(request, pk):
    cat= Cat.objects.get(pk=pk)
    if request.method == "POST":
        cat.delete()
        print(cat)
        return redirect("cats_list")
    return render(request, 'cats/confirm_delete.html', {"cat": cat})

def allVets(request):
    vets = Vet.objects.all()
    return render(request, 'vets/vets_list.html', {'vets': vets})

def vet_details(request,pk):
    found_vet = Vet.objects.get(pk=pk)
    return render(request, 'vets/vet_details.html', {"found_vet": found_vet})

def vet_create(request):
    if request.method == "POST":
        form = VetForm(request.POST)
        if form.is_valid():
            vet = form.save()
            return redirect("vet_details", pk=vet.pk)
    else:
        form = VetForm()
    return render(request, "vets/vet_form.html", {"form": form})

def vet_update(request, pk):
    vet = Vet.objects.get(pk=pk)
    if request.method == "POST":
        form = VetForm(request.POST, instance=vet)
        if form.is_valid():
            vet = form.save()
            return redirect("vet_details", pk=vet.pk)
    else:
        form = VetForm(instance=vet)
    return render(request, "vets/vet_form.html", {"form": form})

def vet_delete(request, pk):
    vet = Vet.objects.get(pk=pk)
    if request.method == "POST":
        vet.delete()
        return redirect("vets_list")
    return render(request, 'vets/confirm_delete.html', {"vet": vet})

class SignUpView(FormView):
    template_name = "registration/sign-up.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("login")  






