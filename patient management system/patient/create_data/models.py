from django.db import models

# Create your models here.
class patient(models.Model):
    patid = models.AutoField(primary_key=True)
    patname = models.CharField(max_length=100)
    patage = models.IntegerField()
    patgender = models.CharField(max_length=10)
    pataddress = models.TextField()
    patphone = models.CharField(max_length=15)
    patemail = models.EmailField()
    patbloodgroup = models.CharField(max_length=5)
    patallergies = models.TextField()
    patcurrentmedications = models.TextField()
    patlastvisitdate = models.DateField()
    patnextvisitdate = models.DateField()
    patstatus = models.CharField(max_length=20)
    patbill = models.FloatField()

    def __str__(self):
        return self.patname