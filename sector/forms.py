from django import forms
from .models import Sector

class SectorForm(forms.ModelForm):

    class Meta:
        model = Sector

        fields = [
            'name',
            'positon',
            'client',
            'isActive'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Piso-Posto-Posicao(A/B/C..)'
            }),

            # 'positon': forms.TextInput(attrs={
            #     'class': 'form-control',
            #     'placeholder': 'Posto de trabalho'
            # }),

            'client': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecione'
            }),
            
            'isActive': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }