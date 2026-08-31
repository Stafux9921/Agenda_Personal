from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Cita, Cliente, Servicio

# Create your views here.

def servicios_iva(request):
    servicios = Servicio.objects.all()
    text = "Servicios con IVA:\n\n"
    for servicio in servicios:
        precio_con_iva = round(servicio.precio * 1.19)

        text += (
            f"{servicio.nombre} - "
            f"Precio: ${servicio.precio} - "
            f"Precio con IVA: ${precio_con_iva}\n"
        )
    return HttpResponse(
        text,
        content_type="text/plain; charset=utf-8"
    )

def total_pagado(request, numero):
    cita = get_object_or_404(Cita, id=numero)

    total = 0
    for pago in cita.pagos.all():
        total += pago.monto

    texto = (
        f"Cita N° {cita.id}\n"
        f"Cliente: {cita.cliente.nombre}\n"
        f"Total pagado: ${total}"
    )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def lista_servicios(request):
    servicios = Servicio.objects.all()
    texto = "Catálogo de servicios\n\n"

    for servicio in servicios:
        texto += (
            f"{servicio.nombre} - "
            f"Precio: ${servicio.precio} - "
            f"Duración: {servicio.duracion_min} minutos\n"
        )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def resumen_servicios(request):
    servicios = Servicio.objects.all()

    suma = 0
    cantidad = 0
    precio_mayor = None

    for servicio in servicios:
        suma += servicio.precio
        cantidad += 1

        if precio_mayor is None or servicio.precio > precio_mayor:
            precio_mayor = servicio.precio

    if cantidad == 0:
        texto = "No hay servicios registrados."
    else:
        promedio = round(suma / cantidad, 2)

        texto = (
            f"Cantidad de servicios: {cantidad}\n"
            f"Precio promedio: ${promedio}\n"
            f"Precio más caro: ${precio_mayor}"
        )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def lista_citas(request):
    citas = Cita.objects.all()
    texto = "Listado de citas\n\n"

    for cita in citas:
        texto += (
            f"{cita.cliente.nombre} - "
            f"{cita.servicio.nombre} - "
            f"Estado: {cita.estado}\n"
        )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def ingresos_facturados(request):
    citas = Cita.objects.all()
    total = 0

    for cita in citas:
        if cita.estado == "atendida":
            total += cita.servicio.precio

    texto = f"Total facturado: ${total}"

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def citas_pendientes(request):
    citas = Cita.objects.all()

    cantidad = 0
    detalle = ""

    for cita in citas:
        if cita.estado == "pendiente":
            cantidad += 1
            detalle += (
                f"{cita.cliente.nombre} - "
                f"{cita.servicio.nombre}\n"
            )

    if cantidad == 0:
        texto = "No hay citas pendientes."
    else:
        texto = (
            f"Cantidad de citas pendientes: {cantidad}\n\n"
            f"{detalle}"
        )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def servicios_economicos(request):
    umbral = 20000
    detalle = ""

    for servicio in Servicio.objects.all():
        if servicio.precio < umbral:
            detalle += (
                f"{servicio.nombre} - "
                f"Precio: ${servicio.precio}\n"
            )

    if detalle == "":
        detalle = "No hay servicios bajo ese precio."

    texto = (
        f"Servicios con precio menor a ${umbral}\n\n"
        f"{detalle}"
    )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def mensaje_estado(request, numero):
    try:
        cita = Cita.objects.get(id=numero)
    except Cita.DoesNotExist:
        return HttpResponse(
            "No existe una cita con ese número.",
            status=404
        )

    if cita.estado == "pendiente":
        mensaje = "La cita está pendiente de confirmación."
    elif cita.estado == "confirmada":
        mensaje = "La cita está confirmada y lista para realizarse."
    else:
        mensaje = "La cita ya fue atendida."

    return HttpResponse(
        mensaje,
        content_type="text/plain; charset=utf-8"
    )

def detalle_cita(request, numero):
    try:
        cita = Cita.objects.get(id=numero)
    except Cita.DoesNotExist:
        return HttpResponse(
            "No existe una cita con ese número.",
            status=404
        )

    total_pagado = 0
    detalle_pagos = ""

    for pago in cita.pagos.all():
        total_pagado += pago.monto
        detalle_pagos += (
            f"- ${pago.monto} mediante {pago.metodo_pago}\n"
        )

    if detalle_pagos == "":
        detalle_pagos = "- No registra pagos.\n"

    saldo = cita.servicio.precio - total_pagado

    if saldo <= 0:
        mensaje_saldo = "La cita está completamente pagada."
    else:
        mensaje_saldo = f"Saldo pendiente: ${saldo}"

    texto = (
        f"Cita N° {cita.id}\n"
        f"Cliente: {cita.cliente.nombre}\n"
        f"Servicio: {cita.servicio.nombre}\n"
        f"Fecha: {cita.fecha_hora}\n"
        f"Estado: {cita.estado}\n"
        f"Precio: ${cita.servicio.precio}\n\n"
        f"Pagos:\n{detalle_pagos}\n"
        f"Total pagado: ${total_pagado}\n"
        f"{mensaje_saldo}"
    )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def tiempo_agendado(request):
    total_minutos = 0

    for cita in Cita.objects.all():
        if cita.estado == "confirmada":
            total_minutos += cita.servicio.duracion_min

    horas = total_minutos // 60
    minutos = total_minutos % 60

    texto = (
        f"Tiempo confirmado: {total_minutos} minutos\n"
        f"Equivalente: {horas} horas y {minutos} minutos"
    )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def citas_por_cliente(request):
    texto = "Citas por cliente\n\n"

    for cliente in Cliente.objects.all():
        cantidad = 0

        for cita in cliente.citas.all():
            cantidad += 1

        marca = ""
        if cantidad > 1:
            marca = " *"

        texto += (
            f"{cliente.nombre}: {cantidad} citas{marca}\n"
        )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def informe_general(request):
    total_citas = 0
    pendientes = 0
    confirmadas = 0
    atendidas = 0
    total_pagado = 0
    pendiente_cobro = 0

    for cita in Cita.objects.all():
        total_citas += 1

        if cita.estado == "pendiente":
            pendientes += 1
        elif cita.estado == "confirmada":
            confirmadas += 1
        else:
            atendidas += 1

        pagado_cita = 0

        for pago in cita.pagos.all():
            pagado_cita += pago.monto
            total_pagado += pago.monto

        saldo = cita.servicio.precio - pagado_cita

        if saldo > 0:
            pendiente_cobro += saldo

    texto = (
        f"Total de citas: {total_citas}\n"
        f"Pendientes: {pendientes}\n"
        f"Confirmadas: {confirmadas}\n"
        f"Atendidas: {atendidas}\n"
        f"Total pagado: ${total_pagado}\n"
        f"Pendiente de cobro: ${pendiente_cobro}"
    )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )

def servicios_populares(request):
    servicios = Servicio.objects.all()
    citas = Cita.objects.all()

    texto = "Servicios más solicitados\n\n"
    mas_solicitado = None
    mayor_cantidad = -1

    for servicio in servicios:
        cantidad = 0

        for cita in citas:
            if cita.servicio_id == servicio.id:
                cantidad += 1

        texto += f"{servicio.nombre}: {cantidad} citas\n"

        if cantidad > mayor_cantidad:
            mayor_cantidad = cantidad
            mas_solicitado = servicio

    if mas_solicitado is None:
        texto += "\nNo hay servicios registrados."
    elif mayor_cantidad == 0:
        texto += "\nNingún servicio tiene citas."
    else:
        texto += (
            f"\nMás solicitado: {mas_solicitado.nombre} "
            f"con {mayor_cantidad} citas."
        )

    return HttpResponse(
        texto,
        content_type="text/plain; charset=utf-8"
    )