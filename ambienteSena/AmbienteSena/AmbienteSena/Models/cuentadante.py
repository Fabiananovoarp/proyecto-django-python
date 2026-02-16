from django.db import models

class Cuentadante(models.Model):
    instructor = models.ForeignKey('AmbienteSena.Instructor', on_delete=models.RESTRICT)
    elemento = models.ForeignKey('AmbienteSena.Elemento', on_delete=models.RESTRICT)
    observacion = models.TextField(blank=True)
    fechaasignacion = models.DateField(auto_now_add=True)

    class Meta:
        db_table = 'cuentadante'
        ###PARA EVITAR DUPLICAODS###
        unique_together = ('instructor', 'elemento')