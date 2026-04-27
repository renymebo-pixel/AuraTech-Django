from django.db import models

class ContactMessage(models.Model):
    nombre = models.CharField(max_length=120, verbose_name="Nombre")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    mensaje = models.TextField(verbose_name="Mensaje")
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de envío")

    class Meta:
        verbose_name = "Mensaje de Contacto"
        verbose_name_plural = "Mensajes de Contacto"
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.nombre} - {self.fecha:%Y-%m-%d %H:%M}"
