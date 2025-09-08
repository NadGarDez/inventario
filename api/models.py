from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

# Create your models here.

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"

    def __str__(self):
        return f'Categoria: {self.nombre}'


class Descuento(models.Model):
    tipo_descuento = (
        ('porcentaje', 'Porcentaje'),
        ('fijo', 'Fijo')
    )


    nombre = models.CharField(max_length=20)
    valor = models.DecimalField(max_digits=15,decimal_places=2)
    tipo =  models.CharField(max_length=10, choices=tipo_descuento, default='porcentaje')

    class Meta:
        verbose_name = "Descuento"
        verbose_name_plural = "Descuentos"
        
    def __str__(self):
        return f'Descuento: {self.nombre}'
        

class Producto(models.Model):
    
    imagen_principal = models.ImageField(upload_to="imagenes_principales/")
    nombre = models.CharField(max_length=100)
    descripcion =  models.TextField()
    descripcion_corta = models.CharField(max_length=100)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name="productos")
    
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

    def __str__(self):
        return f'{self.nombre}'

class Impuesto(models.Model):

    tipo_impuesto = (
        ('porcentaje', 'Porcentaje'),
        ('fijo', 'Fijo')
    )

    nombre = models.CharField(max_length=50)
    valor = models.DecimalField(max_digits=15, decimal_places = 2)
    tipo =  models.CharField(max_length=10, choices=tipo_impuesto, default='porcentaje')

    class Meta:

        verbose_name = "Impuesto"
        verbose_name_plural = "Impuestos"

    def __str__(self):
        return f'{self.nombre}'

class SubProducto(models.Model):
    nombre = models.CharField(max_length=100)
    producto = models.ForeignKey(Producto, on_delete = models.CASCADE, related_name='sub_productos')
    impuestos = models.ManyToManyField(Impuesto, related_name="productos_afectados", blank=True)
    disponibilidad = models.IntegerField()

    class Meta:
        verbose_name = "Sub Producto"
        verbose_name_plural = "Sub Productos"

    def __str__(self):
        return f"Sub Producto {self.pk}"


class Imagen(models.Model):
    imagen = models.ImageField(upload_to="imagenes_productos/")
    sub_producto = models.ForeignKey(SubProducto, related_name="imagenes", on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50)
    
    class Meta:
        verbose_name = "Imagen"
        verbose_name_plural = "Imagenes"


    def __str__(self):
        return f"Imagen: {self.pk}"

class Orden(models.Model):
    discounts = models.ForeignKey(Descuento, related_name="ordenes_relacionadas",on_delete=models.CASCADE, null=True, blank=True)
    creacion = models.DateTimeField(auto_now_add=True)
    ultima_actualizacion = models.DateTimeField(auto_now=True)

   # def save(self, *args, **kwargs):
   #     if not self.id:
   #         self.created_at = timezone.now()
   #     self.updated_at = timezone.now()
   #     super().save(*args, **kwargs)

    def __str__(self):
        return f"Orden #{self.pk}"
    
    class Meta:
        verbose_name = "Orden"
        verbose_name_plural = "Ordenes"
        

        
class ProductoOrdenado(models.Model):
    producto = models.ForeignKey(SubProducto, on_delete= models.CASCADE, related_name="ordenes_relacionadas")
    order = models.ForeignKey(Orden, on_delete = models.CASCADE, related_name="productos_ordenados")
    amount = models.IntegerField()
   
    class Meta:
        verbose_name="Producto Ordenado"
        verbose_name_plural="Productos Ordenados"

    def __str__(self):
        return f'Order item {self.pk} from order {self.producto}'



    
class InformacionDePago(models.Model):

    total_pagado = models.DecimalField(max_digits = 15, decimal_places=2, default=0)

    orden = models.OneToOneField(Orden, on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = "Información de Pago"
        verbose_name_plural = "Informacion de Pago"

    def __str__(self):
        return f"Informacion de pago: {self.pk}"


class PagoEfectivo(models.Model):
    monto = models.DecimalField(max_digits =15 , decimal_places = 2)
    class Meta:
        verbose_name = "Pago en efectivo"
        verbose_name_plural = "Pagos en efectivo"

    def __str__(self):
        return f"Pago en efectivo: {self.pk}"
        


class PagoPunto(models.Model):
    monto = models.DecimalField(max_digits= 15, decimal_places = 2)
    class Meta:
        verbose_name = "Pago con punto de venta"
        verbose_name_plural = "Pagos con punto de venta"

    def __str__(self):
        return f"Pago con punto de venta: {self.pk}"


class PagoMovil(models.Model):
    monto = models.DecimalField(max_digits= 15, decimal_places = 2)
    referencia = models.CharField(max_length=10)


    class Meta:
        verbose_name = "Pago Móvil"
        verbose_name_plural = "Pagos Móviles"

    def __str__(self):
        return f"Pago Móvil: {self.pk}"

class Pago(models.Model):
    
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    orden = models.ForeignKey(InformacionDePago, related_name = 'pagos', on_delete = models.CASCADE)

    class Meta:
        verbose_name = "Pago"
        verbose_name_plural = "Pagos"

    def __str__(self):
        return f"Pago: {self.pk}"

