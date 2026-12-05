
//MASK CNPJ
 $(document).ready(function () {
     $('[data-mask]').each(function () {
         $(this).mask($(this).attr('data-mask'));
     });
 });


// CLICKABLE ROW
$(document).on('click', '.clickable-row', function (event) {

    // Ignora cliques em links e botões dentro da linha
    if ($(event.target).closest('a, button, input, select, textarea').length) {
        return;
    }

    var url = $(this).data('url');

    if (url) {
        window.location.href = url;
    }
});

// SHOW MODAL DELETE
$('#deleteModal').on('show.bs.modal', function (event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');

    console.log('URL:', url);

    $('#modalContentDelete').load(url);

});

// GENERATE NAME AUTOMATICALLY (SECTOR)
$(document).ready(function () {

    function generateName() {

        var floor = $('#id_floor').val();
        var post_work = $('#id_post_work').val();
        var station = $('#id_station').val();
        // var client = $('#id_client').val();
        var client = $('#id_client option:selected').text();

        var name = '';

        
        if(floor == 'n/a'){
            name = 'não se aplica';
             // UPDATE INPUT
            $('#id_name').val(name);
            return;
        }
        

        // FLOOR
        if (floor) {
            name = 'A' + floor;
        }

        // POSITION
        if (post_work && name) {
            name += '-P' + post_work;
        }

        // STATION
        if (station && name) {
            name += '-' + station.toUpperCase();
        }

        // CLIENT
        if (client && name) {
            name += '-' + client.toUpperCase();
        }

        // UPDATE INPUT
        $('#id_name').val(name);
    }

    // LISTEN TO CHANGES
    $('#id_floor, #id_position, #id_station, #id_client')
        .on('change', generateName);

    // GENERATE ON PAGE LOAD
    generateName();

});