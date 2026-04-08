from django.shortcuts import render, redirect, get_object_or_404
from create_data.models import patient

def delete(request):
    patients = patient.objects.all().order_by("patname")
    selected_patient = None

    if request.method == "POST" and "select_patient" in request.POST:
        patid = request.POST.get("id")
        if patid:
            selected_patient = get_object_or_404(patient, patid=patid)

    elif request.method == "POST" and "delete" in request.POST:
        patid = request.POST.get("id")
        selected_patient = get_object_or_404(patient, patid=patid)
        selected_patient.delete()
        return redirect("delete")

    return render(request, "delete.html", {
        "patients": patients,
        "selected_patient": selected_patient
    })
