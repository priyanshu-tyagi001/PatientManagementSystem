from django.shortcuts import render, redirect, get_object_or_404
from create_data.models import patient

def update(request):
    patients = patient.objects.all().order_by("patname")
    selected_patient = None

    if request.method == "POST" and "select_patient" in request.POST:
        
        patid = request.POST.get("id")
        if patid:
            selected_patient = get_object_or_404(patient, patid=patid)

    elif request.method == "POST" and "update" in request.POST:
        
        patid = request.POST.get("id")
        selected_patient = get_object_or_404(patient, patid=patid)

       
        fields = [
            "patname", "patage", "patgender", "pataddress", "patphone",
            "patemail", "patbloodgroup", "patallergies", "patcurrentmedications",
            "patlastvisitdate", "patnextvisitdate", "patstatus", "patbill"
        ]

        for field in fields:
            value = request.POST.get(field)
            if value:  # agar user ne kuch enter kiya
                setattr(selected_patient, field, value)

        selected_patient.save()
        return redirect("update")

    return render(request, "update.html", {
        "patients": patients,
        "selected_patient": selected_patient
    })
