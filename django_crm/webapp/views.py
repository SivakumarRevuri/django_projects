from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required

from .forms import LoginUserForm, RegisterUserForm, CustomerForm
from .models import Customers


# Create your views here.
def home(request):
    return render(request, "webapp/index.html")


def login_view(request):
    form = LoginUserForm()
    if request.method == "POST":
        form = LoginUserForm(request, request.POST)
        if form.is_valid():
            username = request.POST.get("username")
            password = request.POST.get("password")

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("dashboard")
    return render(request, "webapp/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("home")


def register(request):
    form = RegisterUserForm()

    if request.method == "POST":
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")

    return render(request, "webapp/register.html", {"form": form})


@login_required(login_url="login")
def dashboard(request):
    customers = Customers.objects.all()
    context = {"customers": customers}
    return render(request, "webapp/dashboard.html", context=context)


def customer_list(request):
    customers = Customers.objects.all()
    return render(request, "webapp/customer_list.html", {"customers": customers})


def customer_detail(request, id):
    customer = Customers.objects.get(id=id)
    return render(request, "webapp/customer_details.html", {"customer": customer})


def customer_create(request):
    form = CustomerForm()
    if request.method == "POST":
        form = CustomerForm(request, request.POST)
        if form.is_valid():
            form.save()
            return redirect("customer_list")
    return render(request, "webapp/customer_form.html", {"form": form})


def customer_update(request, pk):
    customer = Customers.objects.get(pk=pk)
    # form = CustomerForm()
    if request.method == "POST":
        form = CustomerForm(request, request.POST)
        if form.is_valid():
            form.save()
            return redirect("customer_detail", pk=pk)
    return render(request, "webapp/customer_form.html", {"customer": customer})


def customer_delete(request, pk):
    customer = Customers.objects.get(pk=pk)
    if request.method == "POST":
        customer.delete()
        return redirect("customer_list")
    
