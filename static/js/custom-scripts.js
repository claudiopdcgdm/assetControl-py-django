// show modal
function loadModal(event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');

    $('#modalContent').load(url);
}
$('#deleteModal').on('show.bs.modal', loadModal);

    // line table update
    $(document).ready(function () {

    $('.clickable-row').on('click', function (e) {

        // Não executar quando clicar nos botões ou links
        if ($(e.target).closest('a, button').length) {
            return;
        }

        window.location = $(this).data('href');

    });
});


// cnpj mask
$(document).ready(function () {
    $('[data-mask]').each(function () {
        $(this).mask($(this).attr('data-mask'));
    });
});
