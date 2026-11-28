from django import forms
from .models import Assets,AssetType

class AssetTypeForm(forms.ModelForm):

    class Meta:
        model = AssetType

        fields = [
            'descriptionType'
        ]

        widgets = {
            'descriptionType': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ex: impressora, notebook, desktop...'
            }),
        }

class AssetForm(forms.ModelForm):

    class Meta:
        model = Assets

        fields = [
            'wharehouse',
            'internal_code',
            'serial_number',
            'asset_tag',
            'mac_address',
            'asset_model',
            'asset_type',
            'description',
            'status',
            'sector',
            'suppliers',
            
        ]

        widgets = {
            'wharehouse': forms.Select(attrs={
                'class': 'form-control'
            }),

            'internal_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Código interno'
            }),

            'serial_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Número de série'
            }),

            'asset_tag': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Patrimonio'
            }),
                        
            'mac_address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'MAC'
            }),

            'mac_address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'MAC'
            }),

            'asset_model': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Modelo do equipamento'
            }),

            'asset_type': forms.Select(attrs={
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descrição do equipamento',
                'rows': 3
            }),

            'status': forms.Select(attrs={
                'class': 'form-control'
            }),

            'sector': forms.Select(attrs={
                'class': 'form-control'
            }),

            'suppliers': forms.SelectMultiple(attrs={
                'class': 'form-control'
            }),

            
        }