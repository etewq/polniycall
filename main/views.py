from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Person
from .forms import RegisterForm
from django.contrib.auth import logout

def hello(request):
    return render(request, 'hello.html')


@login_required
def home(request):
    people = Person.objects.all()
    return render(request, 'home.html', {'people': people})


@login_required
def add_person(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        Person.objects.create(name=name, age=age)
        return redirect("home")
    return render(request, "add_person.html")


@login_required
def person_detail(request, pk):
    person = get_object_or_404(Person, pk=pk)
    return render(request, "person_detail.html", {"person": person})


@login_required
def edit_person(request, pk):
    person = get_object_or_404(Person, pk=pk)

    if request.method == "POST":
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.save()
        return redirect("home")

    return render(request, "edit_person.html", {"person": person})


@login_required
def delete_person(request, pk):
    person = get_object_or_404(Person, pk=pk)
    person.delete()
    return redirect("home")

def user_logout(request):
    logout(request)
    return redirect("login")

def register(request):
    if request.user.is_authenticated:
        return redirect("home")  # ✅ если уже вошёл — не даём регаться заново

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"]
            )
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})

