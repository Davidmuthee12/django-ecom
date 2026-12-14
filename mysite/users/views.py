from django.http import HttpResponse
from django.shortcuts import redirect, render

from .forms import CreateUserForm


# Create your views here.
def register(request):
    form = CreateUserForm()
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.is_active = False
            user.save()

            # email verification logic
            subject = "Verify your email to activate account"
            message = ""

            return redirect("index")
    return render(request, "users/register.html", {"form": form})


def email_verification(request):
    pass


def email_verification_sent(request):
    pass


def email_verification_success(request):
    pass


def email_verification_failed(request):
    pass
