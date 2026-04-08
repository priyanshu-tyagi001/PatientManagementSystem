from django.shortcuts import render
from create_data.models import patient

# Create your views here.
def create(request):
    if request.method=="POST":
        patname=request.POST.get('patname')
        patage=request.POST.get('patage')
        patgender=request.POST.get('patgender')
        pataddress=request.POST.get('pataddress')
        patphone=request.POST.get('patphone')
        patemail=request.POST.get('patemail')
        patbloodgroup=request.POST.get('patbloodgroup')
        patallergies=request.POST.get('patallergies')
        patcurrentmedications=request.POST.get('patcurrentmedications')
        patlastvisitdate=request.POST.get('patlastvisitdate')
        patnextvisitdate=request.POST.get('patnextvisitdate')
        patstatus=request.POST.get('patstatus')
        patbill=request.POST.get('patbill')
        pat=patient(patname=patname,patage=patage,patgender=patgender,pataddress=pataddress,patphone=patphone,patemail=patemail,patbloodgroup=patbloodgroup,patallergies=patallergies,patcurrentmedications=patcurrentmedications,patlastvisitdate=patlastvisitdate,patnextvisitdate=patnextvisitdate,patstatus=patstatus,patbill=patbill)
        pat.save()
        return render(request,'create.html',{'message':'Patient Created Successfully'})
    else:
        return render(request,'create.html')