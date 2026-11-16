from django.contrib import admin
from .models import SaisieJour, ResultatCanal, Prospect


@admin.register(Prospect)
class ProspectAdmin(admin.ModelAdmin):
    list_display = ("nom", "entreprise", "telephone", "statut", "responsable", "a_la_corbeille")
    list_filter = ("statut", "a_la_corbeille")
    search_fields = ("nom", "entreprise", "telephone")

@admin.register(SaisieJour)
class SaisieJourAdmin(admin.ModelAdmin):
    list_display = ("date", "utilisateur", "nb_appeles", "nb_joignables")
    list_filter = ("utilisateur",)
    ordering = ("-date",)


@admin.register(ResultatCanal)
class ResultatCanalAdmin(admin.ModelAdmin):
    list_display = ("saisie", "canal", "effectif", "attente", "accord", "refus")
    list_filter = ("canal",)