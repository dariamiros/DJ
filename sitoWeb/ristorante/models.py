from django.db import models

# Create your models here.
class Menu(models.Model):

    #tabella Menu per inserire i valori nelle CARD
    immagine = models.ImageField(upload_to='piatti/', blank=True, null=True) # inserisce le immagini
    name = models.CharField(max_length=100) #titolo
    description = models.TextField() #descrizione piatto
    price = models.FloatField() #prezzo piatto

    # funzione per visualizzare i nomi del piatti nel database
    def __str__(self):
        return self.name
