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
                'id': 'id_name'
            }),
            
            'floor': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': "Andar/Piso",
                'id': 'id_floor'
            }),

            'duty': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': "Andar/Piso",
                'id': 'id_position'
                
            }),


            'position': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': "Posto de trabalho",
                'id': 'id_station'
                
            }),

            'client': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecione',
                'id': 'id_client'
            }),
            
            'isActive': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }