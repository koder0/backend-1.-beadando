from django.db import models

# Create your models here.
class Szak(models.Model):
    szakNev = models.CharField(max_length=100, null=True)
    tamogatott = models.BooleanField(default=False)

    def __str__(self):
        return self.szakNev

class Felvetelizo(models.Model):
    nev = models.CharField(max_length=100)
    szul_ev = models.IntegerField()
    pontszam = models.IntegerField()
    szak = models.ForeignKey(Szak,on_delete=models.CASCADE)

    def __str__(self):
        return self.nev+"("+str(self.szak)+")"


