from django import forms
from .models import Assets,AssetType

class AssetTypeForm(forms.ModelForm):
    check = forms.BooleanField(
            required=False,
    )
    class Meta:
        model = AssetType

        fields = [
            'descriptionType'
        ]

        widgets = {
            'descriptionType': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'impressora, notebook, desktop...'
            }),
        }

class AssetForm(forms.ModelForm):
    check = forms.BooleanField(
        required=False,
    )
    class Meta:
        model = Assets

        fields = [
            'wharehouse',
            'internal_code',
            'serial_number',
            'asset_tag',
            'mac_address',
            'ip',
            'gratuitous_loan',
            'guarantee_days',
            'manufacturer',
            'asset_model',
            'asset_type',
            'description',
            'status',
            'network_config',
            'sector',
            'supplier',
            
        ]

        widgets = {
            'wharehouse': forms.Select(attrs={
                'class': 'form-control',
                'data-field': 'generic-select',
                'data-target': 'id_wharehouse'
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

            'network_config': forms.Select(attrs={
                'class': 'form-control'
            }),

            'ip': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ip'
            }),

            'gratuitous_loan': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecione'
            }),
            
            'guarantee_days': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'garantia(dias)'
            }),

            'manufacturer': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Fabricante'
            }),
            
            'asset_model': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Modelo do equipamento'
            }),

            'asset_type': forms.Select(attrs={
                'class': 'form-control',
                'data-field': 'generic-select',
                'data-target': 'id_asset_type'
                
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

            'supplier': forms.SelectMultiple(attrs={
                'class': 'form-control select2'
            }),
        }