from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import OrdenCitas
from .forms import OrdenCitasForm


def lista_citas(request):
    qs = OrdenCitas.objects.select_related(
        'cliente', 'mascota', 'veterinario'
    )
    paginator = Paginator(qs, 10)  # 10 citas por página
    citas = paginator.get_page(request.GET.get('page'))
    return render(request, 'citas/lista.html', {'citas': citas})


def crear_cita(request):
    if request.method == 'POST':  # el usuario envió el formulario
        form = OrdenCitasForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('CitasMedicas:lista')
    else:  # GET: mostrar el formulario vacío
        form = OrdenCitasForm()

    return render(
        request,
        'citas/formulario.html',
        {'form': form, 'titulo': 'Nueva Cita'},
    )


def editar(request, pk):
    cita = get_object_or_404(OrdenCitas, pk=pk)
    if request.method == 'POST':
        form = OrdenCitasForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            return redirect('CitasMedicas:lista')
    else:
        form = OrdenCitasForm(instance=cita)

    return render(
        request,
        'citas/formulario.html',
        {'form': form, 'titulo': f'Editar Cita {cita.numero_orden}'},
    )


def eliminar_cita(request, pk):
    cita = get_object_or_404(OrdenCitas, pk=pk)
    if request.method == 'POST':  # llega solo si el usuario pulsó "Aceptar"
        cita.delete()
        return redirect('CitasMedicas:lista')

    return render(request, 'citas/eliminar.html', {'cita': cita})