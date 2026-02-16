from django.utils import timezone
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages

from ..Models.instructor import Instructor
from ..Models.ambiente import Ambiente
from ..Models.ingreso import Ingreso

def RegistrarIngreso(request):
    # Siempre cargamos los datos para el template
    instructores = Instructor.objects.all().order_by('NombreCompleto')
    ambientes = Ambiente.objects.all().order_by('NombreAmbiente')

    if request.method == 'POST':
        instructor_id = request.POST.get('instructor')
        ambiente_id = request.POST.get('ambiente')
        observacion = request.POST.get('observacion')

        if instructor_id and ambiente_id:  # validación mínima
            try:
                instructor = get_object_or_404(Instructor, id=instructor_id)
                ambiente = get_object_or_404(Ambiente, id=ambiente_id)

                ingreso = Ingreso(
                    instructor = instructor,
                    ambiente = ambiente,   
                    observacion = observacion
                )
                ingreso.save()

                messages.success(request, 'Ingreso registrado correctamente.')
                return redirect('/Ingreso/ListarIngresos')
            except Exception as e:
                messages.error(request, f'Ocurrió un error: {e}')
        else:
            messages.error(request, 'Debes seleccionar instructor y ambiente.')

    return render(request, 'Ingreso/RegistrarIngreso.html', {
        'instructores': instructores,
        'ambientes': ambientes
    })

###LISTAR INGRESOS###
def ListarIngresos(request):
    listadoIngresos = Ingreso.objects.filter(fechaHoraSalida__isnull=True).select_related("instructor","ambiente")
    return render(request,'Ingreso/ListarIngresos.html', {'ingresos' : listadoIngresos})

###Listar Salida###
def RegistrarSalida(request):
    ingreso = get_object_or_404(Ingreso, id=request.POST.get('id'))
    if ingreso.fechaHoraSalida is None: 
        ingreso.fechaHoraSalida = timezone.now()
        ingreso.save()
        messages.success(request, "Salida registrada correctamente.")
    else:
        messages.warning(request, "Este ingreso ya tenía una salida registrada.")
    return redirect('/Ingreso/ListarIngresos')