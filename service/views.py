from django.shortcuts import render
from django.http import HttpResponseForbidden,JsonResponse,HttpResponse
from django.http import JsonResponse
import json
from django.conf import settings
from django.http import JsonResponse
from pathlib import Path

# Create your views here.
def get_teste(request):
    try:
        file_path = Path(settings.BASE_DIR) / 'datas' / 'countries_states_cities.json'

        with open(file_path, 'r', encoding='utf-8') as file:
            countries_states_cities = json.load(file)

        data = [
            {
                'id': country_state_city['id'],
                'name': country_state_city['name'],
                'code_iso': country_state_city['iso2'],
            }
            for country_state_city in countries_states_cities
        ]

        return JsonResponse(data, safe=False)

    except Exception as e:
        return JsonResponse({
            'error': str(e)
        }, status=500)
    
def read_countries(request):
    try:
        file_path = Path(settings.BASE_DIR) / 'datas' / 'countries_states_cities.json'

        with open(file_path, 'r', encoding='utf-8') as file:
            countries_states_cities = json.load(file)

        data = [
            {
                'id': country_state_city['id'],
                'name': country_state_city['name'],
                'code_iso': country_state_city['iso2'],
            }
            for country_state_city in countries_states_cities
        ]

        return JsonResponse(data, safe=False)

    except Exception as e:
        return JsonResponse({
            'error': str(e)
        }, status=500)
             
def read_ufs(request, id_country):
    try:
        file_path = Path(settings.BASE_DIR) / 'datas' / 'countries_states_cities.json'

        with open(file_path, 'r', encoding='utf-8') as file:
            countries = json.load(file)

        # Localiza o país selecionado
        country = next(
            (c for c in countries if str(c['name']) == str(id_country)),
            None
        )
        print(country)

        if not country:
            return JsonResponse([], safe=False)

        # Retorna somente os estados do país
        data = [
            {
                'id': state['id'],
                'name': state['name'],
                'code_iso': state.get('state_code', '')
            }
            for state in country.get('states', [])
        ]

        return JsonResponse(data, safe=False)

    except Exception as e:
        return JsonResponse({
            'error': str(e)
        }, status=500)

def read_cities(request, id_federation):
    try:
        file_path = Path(settings.BASE_DIR) / 'datas' / 'countries_states_cities.json'

        with open(file_path, 'r', encoding='utf-8') as file:
            countries = json.load(file)

        # Procura o estado dentro dos países
        federation = next(
            (
                state
                for country in countries
                for state in country.get('states', [])
                if state['name'].lower() == id_federation.lower()
            ),
            None
        )

        if not federation:
            return JsonResponse([], safe=False)

        # Retorna as cidades do estado
        data = [
            {
                'id': city['id'],
                'name': city['name']
            }
            for city in federation.get('cities', [])
        ]

        return JsonResponse(data, safe=False)

    except Exception as e:
        return JsonResponse({
            'error': str(e)
        }, status=500)