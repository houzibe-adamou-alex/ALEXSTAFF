from django.db import models

class Employe(models.Model):
    nom = models.CharField(max_length=100)
    poste = models.CharField(max_length=100)
    salaire = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nom

class Prime(models.Model):
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE, related_name='primes')
    motif = models.CharField(max_length=200)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.employe.nom} - {self.montant}€"