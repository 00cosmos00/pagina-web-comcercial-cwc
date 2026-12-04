from django import forms
from .models import Categoria, Producto


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ej: Puertas de Pino Oregón, Molduras, Tableros...',
                'autocomplete': 'off',
            }),
        }


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'categoria', 'descripcion', 'imagen']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ej: Puerta Oregón 6 Vidrios 80x200 cm',
                'autocomplete': 'off',
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-select',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'Descripción opcional (medidas, espesor, tipo de madera, uso recomendado). Si la dejas en blanco se generará una ficha técnica automática.',
            }),
            'imagen': forms.ClearableFileInput(attrs={
                'class': 'file-input',
                'accept': 'image/*',
            }),
        }
