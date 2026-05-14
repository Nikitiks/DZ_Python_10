from django.shortcuts import redirect, render
from django.http import HttpResponseNotAllowed
from .forms import InstitutionForm
# Create your views here.


def formInstitution(request):
    return render(request, "form-institution.html",{"form": InstitutionForm()})

def postInstitution(request):
    if(request.method == 'POST'):
        valueForm = InstitutionForm(request.POST)
        if valueForm.is_valid():
            name = valueForm.cleaned_data["name_field"]
            date = valueForm.cleaned_data["date_field"]
            participants = request.POST.getlist("participants_field")

            return render(request,"institutionPage.html",{
                "name": name,
                "date": date,
                "participants": participants
            })
        else:
            return render(request, "form-institution.html", {"form": valueForm})
        
    return HttpResponseNotAllowed(["POST"]) 