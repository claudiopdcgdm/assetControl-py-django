from django import forms
from .models import Sector

class SectorForm(forms.ModelForm):

    class Meta:
        model = Sector

        fields = [
            'name',
            'floor',
            'post_work',
            'station',
            'client',
            'description',
            'isActive'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Endereço',
                'readonly': True,
                'id': 'id_name'
            }),
            
            'floor': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_floor',
                
            }),
            
            'post_work': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_post_work'
                
            }),

            'station': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_station'
                
            }),


            'client': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecione',
                'id': 'id_client'
            }),

            'description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Descrição',
            }),
                        
            'isActive': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }