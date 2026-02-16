from django.db import models

class Ingreso(models.Model):
    instructor = models.ForeignKey('AmbienteSena.Instructor', on_delete=models.RESTRICT)
    ambiente = models.ForeignKey('AmbienteSena.Ambiente', on_delete=models.RESTRICT)
    fechaHoraEntrada = models.DateTimeField(auto_now_add=True)
    fechaHoraSalida = models.DateTimeField(null=True, blank=True)
    observacion = models.CharField(max_length=255)

    class Meta:
        db_table='ingreso'