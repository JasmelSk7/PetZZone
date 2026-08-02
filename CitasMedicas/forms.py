from django import forms
from .models import OrdenCitas


class OrdenCitasForm(forms.ModelForm):
    class Meta:
        model = OrdenCitas
        # numero_orden, fecha_ingreso y fecha_actualizacion NO van: son automáticos
        fields = ['cliente','mascota','veterinario','motivo_consulta','estado',]
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'mascota': forms.Select(attrs={'class': 'form-select'}),
            'veterinario': forms.Select(attrs={'class': 'form-select'}),
            'motivo_consulta': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3}
            ),
            'estado': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'motivo_consulta': 'Motivo de la consulta',
            'veterinario': 'Veterinario asignado',
        }

    def clean(self):
        cleaned_data = super().clean()
        cliente = cleaned_data.get('cliente')
        mascota = cleaned_data.get('mascota')

        # Regla de negocio: la mascota debe pertenecer al cliente seleccionado
        if cliente and mascota and mascota.cliente_id != cliente.id:
            raise forms.ValidationError(
                'La mascota seleccionada no pertenece al cliente seleccionado.'
            )

        return cleaned_data