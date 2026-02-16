from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages

from ..Models.instructor import Instructor
from ..Models.elemento import Elemento
from ..Models.cuentadante import Cuentadante

###REGISTRAR CUENTADANTE###w
def RegistrarCuentadante(request):
    if request.method == 'POST':
        instructor_id = request.POST.get('instructor')
        elementos_id = request.POST.getlist('elementos[]')
        observacion = request.POST.get('observacion')

        try:
            ###VERIFICAR SI EXISTE EL INSTRUCTOR###
            instructor = get_object_or_404(Instructor, id = instructor_id)

            ####VERIFICAR SI SELECCIONO UN ELEMENTO AL MENOS####
            if not elementos_id:
                messages.error(request,'Debe seleccionar al menos un elemento')
                return redirect('/Cuentadante/RegistrarCuentadante')
            ###RECORREMOS LOS ELEMENTOS###
            for elemento_id in elementos_id:
                ###VERIFICAR SI EXISTE EL ELEMENTO###
                elemento = get_object_or_404(Elemento, id = elemento_id)
                ###EVITAR DUPLICADOS###
                if Cuentadante.objects.filter( instructor = instructor, elemento = elemento).exists():
                    messages.warning(request,f" El elemento: ' {elemento.Nombre} 'Ya esta asignado el instructor:' {instructor.NombreCompleto}")
                    continue
                ###Crear los objectos cuentadante###
                cuentadante = Cuentadante(
                    instructor = instructor,
                    elemento = elemento,
                    observacion = observacion
                )
                ### GUARDAR DATOS###
                cuentadante.save()
            messages.success(request,'Asignacion de elementos Realizada correctamente')  
            return redirect('/Cuentadante/RegistrarCuentadante')
        except Exception as e:
            messages.error(request,f' Ocurrrio un error { e }')
            return redirect('/Cuentadante/RegistrarCuentadante')
    else:
        listadoInstructores = Instructor.objects.all().order_by('NombreCompleto')
        listadoElementos = Elemento.objects.all().order_by('Nombre')
        return render(request,"Cuentadante/RegistrarCuentadante.html", {'instructores' : listadoInstructores, 'elementos' : listadoElementos})
    
###LISTAR CUENTADANTES###
def ListarCuentadante(request):
    listadoCuentadantes = Cuentadante.objects.select_related('instructor','elemento').all().order_by('instructor__NombreCompleto','elemento__Nombre')
    return render(request,'Cuentadante/ListarCuentadante.html', {'cuentadantes' : listadoCuentadantes})
             
##ELIMINAR CUENTADANTE###
def EliminarCuentadante(request):
    if request.method == 'POST':
        if request.POST.get('id'):
            cuentadante= Cuentadante.objects.get(id=request.POST.get('id'))
            cuentadante.delete()

            return redirect('/Cuentadante/ListarCuentadante')
    