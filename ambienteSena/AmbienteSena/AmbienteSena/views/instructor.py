from django.contrib import messages
from django.shortcuts import redirect, render
from AmbienteSena.Models import Instructor


def RegistrarInstructor(request):
    if request.method == 'POST':
        if request.POST.get('nombre') and request.POST.get('area') and request.POST.get('celular') and request.POST.get('cedula'):
            try:
                instructor = Instructor()
                instructor.NombreCompleto = request.POST.get('nombre')
                instructor.Area = request.POST.get('area')
                instructor.Celular = request.POST.get('celular')
                instructor.Cedula = request.POST.get('cedula')
                instructor.save()
                messages.success(request,'Instructor Registrado Correctamente')
            except Exception as e:
                messages.error(request,'Ocurrio un Error en el Sistema')
            return redirect('/Instructores/ListarInstructores')

    else:
        return render(request,'Instructores/RegistrarInstructor.html')


##Metodo Para Listar Instructores## 
def ListarInstructores(request):
    try:
        listadoInstructores = Instructor.objects.all().order_by('-id')
        return render(request,'Instructores/ListarInstructores.html', {'listadoInstructores': listadoInstructores})
    except Exception as e:
        messages.error(request,'Ocurrio un error en el sistema')
    return render(request,'Instructores/ListarInstructores.html', {'listadoInstructores': listadoInstructores})

###METODO ELIMINAR INSTRUCTOR###
def EliminarInstructor(request):
    if request.method == 'POST':
        try:
            instructor = Instructor.objects.get(id = request.POST.get('id'))
            instructor.delete()
            messages.success(request,'Instructor Eliminado Correctamente')
        except Exception as e:
            messages.error(request,f'Ocurrio un error en el sistema. Intentelo mas tarde { e }')
        return redirect('/Instructores/ListarInstructores')
    
###Actualizar Instructor###
def ActualizarInstructor(request, id_instructor):
    if request.method == 'POST':
        if request.POST.get('nombre') and request.POST.get('area') and request.POST.get('celular') and request.POST.get('cedula'):
            try:
                instructor = Instructor.objects.get(id = id_instructor)
                instructor.NombreCompleto = request.POST.get('nombre')
                instructor.Area = request.POST.get('area')
                instructor.Celular = request.POST.get('celular')
                instructor.Cedula = request.POST.get('cedula')
                instructor.save()
                messages.success(request,'Instructor actualizado correctamente')
            except Exception as e:
                messages.error(request,f'Ocurrio un error en el sistema. Intentelo mas tarde { e }')
            return redirect('/Instructores/ListarInstructores')
        else:
            messages.error(request,'Falta Digitar un campo')
            return redirect('/Instructores/ListarInstructores')
    else:
        try:
            instructor = Instructor.objects.filter(id = id_instructor)
            return render(request,'Instructores/ActualizarInstructor.html', {'instructor': instructor})
        except Exception as e:
            messages.error(request,f'Ocurrio un error en el sistema, Intentelo mas tarde { e }')
            return redirect('/Instructores/ListarInstructores')