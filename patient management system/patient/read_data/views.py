from django.shortcuts import render

# Create your views here.
from create_data.models import patient
def read(request):
    patients = patient.objects.all()
    return render(request, 'read.html', {'patients': patients})