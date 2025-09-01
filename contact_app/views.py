from django.shortcuts import render , redirect
from .forms import Contactform
from .models import Contact
from django.contrib import messages


# Create your views here.
def contact_view(request):
    if request.method =="POST":
        form = Contactform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your details were saved.")
            return redirect("contact_list")

    else:
        form = Contactform()
        return render(request, "contact_form.html",{"form":form})

def contact_list(request):
    contacts = Contact.objects.all()
    return render(request,"contact_list.html", {"contacts":contacts})

