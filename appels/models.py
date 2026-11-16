from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.conf import settings


class SaisieJour(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saisies')
    date = models.DateField(default=timezone.localdate)
    nb_appeles = models.PositiveIntegerField()
    nb_joignables = models.PositiveIntegerField()

    class Meta:
        unique_together = ('utilisateur', 'date')   # une saisie par assistant et par jour

    def nb_injoignables(self):
        return self.nb_appeles - self.nb_joignables

    def __str__(self):
        return f"Saisie de {self.utilisateur} du {self.date:%d/%m/%Y}"


class ResultatCanal(models.Model):
    CANAL_CHOIX = [
        ('rappel', 'À rappeler'),
        ('courrier', 'Courrier'),
        ('mail', 'Mail'),
        ('rdv', 'RDV'),
        ('whatsapp', 'WhatsApp'),
    ]

    saisie = models.ForeignKey(SaisieJour, on_delete=models.CASCADE, related_name='resultats')
    canal = models.CharField(max_length=20, choices=CANAL_CHOIX)
    effectif = models.PositiveIntegerField()
    attente = models.PositiveIntegerField(default=0)
    accord = models.PositiveIntegerField(default=0)   # = clients

    def refus(self):
        return self.effectif - self.accord - self.attente

    def __str__(self):
        return f"{self.get_canal_display()} ({self.saisie.date:%d/%m/%Y})"


class Prospect(models.Model):
    STATUTS = [
        ("nouveau", "Nouveau"),
        ("indisponible", "Indisponible"),
        ("joignable", "Joignable – action à choisir"),
        ("a_rappeler", "À rappeler"),
        ("courrier", "Courrier à envoyer"),
        ("a_rencontrer", "À rencontrer"),
        ("rencontre", "Rencontré"),
        ("client", "Client"),
        ("non_converti", "Non converti"),
    ]

    nom = models.CharField(max_length=150)
    entreprise = models.CharField(max_length=150, blank=True)
    telephone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    adresse = models.CharField(max_length=255, blank=True)
    source = models.CharField(max_length=100, blank=True)
    montant_estime = models.PositiveIntegerField(null=True, blank=True)
    notes = models.TextField(blank=True)

    statut = models.CharField(max_length=20, choices=STATUTS, default="nouveau")
    responsable = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="prospects",
    )
    a_la_corbeille = models.BooleanField(default=False)
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} - {self.entreprise}" if self.entreprise else self.nom

