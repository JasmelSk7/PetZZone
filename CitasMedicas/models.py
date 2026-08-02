from django.core.validators import RegexValidator
from django.db import models


class Cliente(models.Model):
    nombre = models.CharField(max_length=120)
    telefono = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                r'^\d{7,10}$', 'El teléfono debe tener 7 o 10 dígitos.'
            )
        ],
    )
    correo = models.CharField(max_length=50, unique=True)
    direccion = models.CharField(max_length=70)

    class Meta:
        db_table = 'cliente'

    def __str__(self):
        return f'{self.nombre} ({self.correo})'


class Mascota(models.Model):
    nombre = models.CharField(max_length=50)
    especie = models.CharField(max_length=30)
    raza = models.CharField(max_length=50)
    edad = models.CharField(
        max_length=20,
        validators=[
            RegexValidator(
                r'^\d{1,2} (años|meses)$',
                'Información no válida. Ejemplo: 2 años o 6 meses.',
            )
        ],
    )
    cliente = models.ForeignKey(
        Cliente, on_delete=models.PROTECT, related_name='mascotas'
    )

    class Meta:
        db_table = 'mascota'

    def __str__(self):
        return f'{self.nombre} - {self.especie} - {self.edad}'


class Veterinario(models.Model):
    nombre = models.CharField(max_length=120)
    telefono = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                r'^\d{7,10}$', 'El teléfono debe tener 7 o 10 dígitos.'
            )
        ],
    )
    correo = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = 'veterinario'

    def __str__(self):
        return f'{self.nombre} ({self.correo})'


class OrdenCitas(models.Model):
    class Estado(models.TextChoices):
        PROGRAMADA = 'PROGRAMADA', 'Programada'
        EN_ESPERA = 'EN_ESPERA', 'En espera'
        EN_ATENCION = 'EN_ATENCION', 'En atención'
        COMPLETADA = 'COMPLETADA', 'Completada'
        CANCELADA = 'CANCELADA', 'Cancelada'
        NO_ASISTIO = 'NO_ASISTIO', 'No asistió'

    numero_orden = models.CharField(max_length=10, unique=True, editable=False)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    mascota = models.ForeignKey(Mascota, on_delete=models.PROTECT)
    veterinario = models.ForeignKey(
        Veterinario, on_delete=models.SET_NULL, null=True, blank=True
    )
    motivo_consulta = models.TextField()
    estado = models.CharField(
        max_length=25, choices=Estado.choices, default=Estado.PROGRAMADA
    )
    fecha_ingreso = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'orden_citas'
        ordering = ['-fecha_actualizacion']

    def save(self, *args, **kwargs):
        # Genera el consecutivo OC-001, OC-002... la primera vez
        # Lee la última orden, le suma 1 y reformatea con relleno a 3 dígitos.
        if not self.numero_orden:
            ultima = OrdenCitas.objects.order_by('-id').first()
            n = (
                (int(ultima.numero_orden.split('-')[1]) + 1)
                if (ultima and ultima.numero_orden)
                else 1
            )
            self.numero_orden = f'OC-{n:03d}'
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.numero_orden} - {self.mascota.nombre}'