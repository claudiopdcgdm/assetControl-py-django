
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

// GENERATE internal_address AUTOMATICALLY (SECTOR)
$(document).ready(function () {

    function generateinternal_address() {

        var floor = $('#id_floor').val();
        var post_work = $('#id_post_work').val();
        var station = $('#id_station').val();
        // var client = $('#id_client').val();
        var client = $('#id_client option:selected').text();

        var internal_address = '';

        
        if(floor == 'n/a'){
            internal_address = 'não se aplica';
             // UPDATE INPUT
            $('#id_internal_address').val(internal_address);
            return;
        }
        

        // FLOOR
        if (floor) {
            internal_address = 'A' + floor;
        }

        // POSITION
        if (post_work && internal_address) {
            internal_address += '-P' + post_work;
        }

        // STATION
        if (station && internal_address) {
            internal_address += '-' + station.toUpperCase();
        }

        // CLIENT
        if (client && internal_address) {
            internal_address += '-' + client.toUpperCase();
        }

        // UPDATE INPUT
        $('#id_internal_address').val(internal_address);
    }

    // LISTEN TO CHANGES
    $('#id_floor, #id_position, #id_station, #id_client')
        .on('change', generateinternal_address);

    // GENERATE ON PAGE LOAD
    generateinternal_address();

});