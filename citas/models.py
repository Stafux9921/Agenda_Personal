from django.db import models

# Create your models here.

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True)

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

class Servicio(models.Model):
    nombre = models.CharField(max_length=80)
    precio = models.IntegerField()
    duracion_min = models.IntegerField(default=30)

    class Meta:
        verbose_name = "Servicio"
        verbose_name_plural = "Servicios"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

class Cita(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='citas') # protect para que no se pueda eliminar un cliente si tiene citas asociadas
    servicio = models.ForeignKey(Servicio, on_delete=models.PROTECT, related_name='citas')
    fecha_hora = models.DateTimeField()
    Estado_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('atendida', 'Atendida'),
    ]
    estado = models.CharField(max_length=20, choices=Estado_CHOICES, default='pendiente')

    class Meta:
        verbose_name = "Cita"
        verbose_name_plural = "Citas"
        ordering = ["fecha_hora"]

    def __str__(self):
        return f"{self.cliente} - {self.servicio} - {self.fecha_hora}"

class Pago(models.Model):
    cita = models.ForeignKey(Cita, on_delete=models.PROTECT, related_name='pagos')
    monto = models.IntegerField()
    metodo_pago = models.CharField(max_length=20)

    class Meta:
        verbose_name = "Pago"
        verbose_name_plural = "Pagos"
        ordering = ["cita"]

    def __str__(self):
        return f"Pago de {self.monto} para {self.cita}"