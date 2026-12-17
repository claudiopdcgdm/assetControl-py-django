// CARREGA COMBO PAIS
$(document).ready(function() {
    $.get('/service/get-countries/', function(data) {

        let select = $('#id_country');

        select.empty();
        select.append(new Option('Selecione um país', ''));

        data.forEach(function(country) {
            //EXIBE O NOME DO PAIS E GRAVA O NOME NO BANCO
            select.append(new Option(country.name, country.name));
            
        });
        

    }).fail(function(xhr) {
        console.log('Erro ao carregar países:', xhr.responseText);
    });

});

// CARREGA COMBO ESTADOS (UFs)
// ID-COUNTRY NA VERDADE É  NOME,, FAÇO A BUSCA POR NOME DO PAIS
$('#id_country').on('change', function() {

    let countryId = $(this).val();
    let select = $('#id_federation');
    console.log(countryId)

    select.empty();
    select.append(new Option('Selecione uma UF', ''));

    if (!countryId) return;

    $.get(`/service/get-ufs/${countryId}/`, function(data) {

        data.forEach(function(uf) {
            select.append(
                new Option(uf.name, uf.name)
            );
            console.log('NAME: ', uf.name)
            console.log('ID: ', uf.id)
        });

    }).fail(function(xhr) {
        console.log('Erro ao carregar UFs:', xhr.responseText);
    });

});

// CARREGA COMBO CIDADES
// ID-FEDERATION NA VERDADE É  NOME,, FAÇO A BUSCA POR NOME DO ESTADO
$('#id_federation').on('change', function() {

    let federationName = $(this).val();
    let select = $('#id_city');

    select.empty();
    select.append(new Option('Selecione uma cidade', ''));

    if (!federationName) return;

    $.get(`/service/get-cities/${encodeURIComponent(federationName)}/`, function(data) {

        data.forEach(function(city) {
            select.append(new Option(city.name, city.name));
        });

    }).fail(function(xhr) {
        console.log('Erro ao carregar cidades:', xhr.responseText);
    });

});
