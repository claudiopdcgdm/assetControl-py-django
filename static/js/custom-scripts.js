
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

// GENERATE internal_address AUTOMATICALLY (SECTOR)
$(document).ready(function () {

    function generateinternal_address() {

        var floor = $('#id_floor').val();
        var post_work = $('#id_post_work').val();
        var station = $('#id_station').val();
        var sector_name = $('#id_sector_name').val();

        var internal_address = '';

        // SECTOR NAME: 3 FIRST LETTERS + DIGIT
        if (sector_name) {
            var sector_code = sector_name
                .trim()
                .substring(0, 3)
                .toUpperCase();

            internal_address += sector_code;
        }

        // FLOOR
        if (floor) {
            internal_address += (internal_address ? '-' : '') + 'A' + floor;
        }

        // POSITION
        if (post_work) {
            internal_address += (internal_address ? '-' : '') + 'P' + post_work;
        }

        // STATION
        if (station) {
            internal_address += (internal_address ? '-' : '') + station.toUpperCase();
        }

        // UPDATE INPUT
        $('#id_internal_address').val(internal_address);
    }

    // LISTEN TO CHANGES
    $('#id_floor, #id_post_work, #id_station, #id_sector_name')
        .on('change keyup', generateinternal_address);

    // GENERATE ON PAGE LOAD
    generateinternal_address();

});

// --------------------------------------------------

// SHOW MODAL DELETE
$('#genericModal').on('show.bs.modal', function (event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');
    var modalTitle = button.data('modal-title')

    console.log('URL:', url);
    console.log('Modal Title:', modalTitle);

    $('#genericModal .modal-title').text(modalTitle);
    $('#modalContentGeneric').load(url);

});

// SHOW MODAL CREATE
$('#createModal').on('show.bs.modal', function (event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');

    console.log('URL:', url);

    $('#modalContentCreate').load(url);

});

// SHOW MODAL CREATE
$('#createModal2').on('show.bs.modal', function (event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');

    console.log('URL:', url);

    $('#modalContentCreate2').load(url);

});

// CREATE ITEM IN MODALS (BUTTON +)
$(document).on('submit', '#formGeneric', function(e) {

e.preventDefault();

var form = $(this);

$.ajax({
        type: 'POST',
        url: form.attr('action'),
        data: form.serialize(),

        success: function(response) {

            if (response.success) {

                // ADICIONA O NOVO ENDEREÇO NO SELECT
                var newOption = new Option(
                    response.text,
                    response.id,
                    true,
                    true
                );

                
                $('[data-field="generic-select"]')
                    .append(newOption)
                    .trigger('change');

                // FECHA O MODAL
                $('#createModal').modal('hide');

            } else {

                // EXIBE ERROS DE VALIDAÇÃO
                $('#createModal .modal-body').html(response);

            }
        }
    });

});



