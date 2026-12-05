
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