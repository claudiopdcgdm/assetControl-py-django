//MASK (CNPJ, CEP, PHONE...)
 $(document).ready(function () {
     $('[data-mask]').each(function () {
         $(this).mask($(this).attr('data-mask'));
     });
 });

 // CONVERTER TEXTO PARA MAIÚSCULO
$(document).ready(function () {

    $('[data-uppercase]').on('input', function () {
        this.value = this.value.toLocaleUpperCase('pt-BR');
    });

});


// GENERATE internal_address AUTOMATICALLY (SECTOR)
$(document).ready(function () {

    function generateinternal_address() {

        var id_wharehouse = $('#id_wharehouse').val();
        var floor = $('#id_floor').val();
        var post_work = $('#id_post_work').val();
        var station = $('#id_station').val();
        var sector_name = $('#id_sector_name').val();

        var internal_address = '';

        console.log('WHAREHOUSE')
        console.log(id_wharehouse)

        // WHAREHOUSE ID
        if (id_wharehouse) {
            internal_address += 'WH' + id_wharehouse + '/';
        }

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
            internal_address += (internal_address ? '/' : '') + 'A' + '-' + floor;
        }

        // POSITION
        if (post_work) {
            internal_address += (internal_address ? '/' : '') + 'P' + '-' + post_work;
        }

        // STATION
        if (station) {
            internal_address += (internal_address ? '/' : '') + station.toUpperCase();
        }

        // UPDATE INPUT
        $('#id_internal_address').val(internal_address);
    }

    // LISTEN TO CHANGES
    $('#id_wharehouse, #id_floor, #id_post_work, #id_station, #id_sector_name')
        .on('change keyup', generateinternal_address);

    // GENERATE ON PAGE LOAD
    generateinternal_address();

});