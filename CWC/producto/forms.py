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
        fields = ['nombre', 'imagen', 'categoria']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ej: Puerta Oregón 6 Vidrios 80x200 cm',
                'autocomplete': 'off',
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-select',
            }),
            'imagen': forms.ClearableFileInput(attrs={
                'class': 'file-input',
                'accept': 'image/*',
            }),
        }
