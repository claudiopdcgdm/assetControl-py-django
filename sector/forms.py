from django import forms
from .models import Sector

class SectorForm(forms.ModelForm):

    class Meta:
        model = Sector

        fields = [
            'name',
            'floor',
            'duty',
            'position',
            'client',
            'isActive'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'name',
                'readonly': True,
                'value':'12345'
            }),
            
            'floor': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': "Andar/Piso",
            }),

            'duty': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': "Andar/Piso",
            }),


            'position': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': "Posto de trabalho",
            }),

            'client': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecione'
            }),
            
            'isActive': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }