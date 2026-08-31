from django.contrib import admin
from .models import Cita, Cliente, Pago, Servicio

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono')
    search_fields = ('nombre',)
    ordering = ('nombre',)
@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'duracion_min')
    search_fields = ('nombre',)
    ordering = ('precio',)

@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'servicio', 'fecha_hora', 'estado')
    search_fields = ('cliente__nombre', 'servicio__nombre')
    list_filter = ('estado',)
    ordering = ('estado',)

@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('cita', 'monto', 'metodo_pago')
    search_fields = ('cita__cliente__nombre', 'cita__servicio__nombre')
    ordering = ('monto',)