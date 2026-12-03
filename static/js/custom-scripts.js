// SHOW MODAL DELETE
$('#deleteModal').on('show.bs.modal', loadModal);
function loadModal(event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');
    console.log('URLlll: ', url)
    $('#modalContentDelete').load(url);
}



// SHOW MODAL CREATE
// $('#createModal').on('show.bs.modal', loadModalCreate);
// function loadModalCreate(event) {
//     var button = $(event.relatedTarget);
//     var url = button.data('url');
   
//     console.log('URLlll: ', url)

//     $('#modalContentCreate').load(url);
// }

// Carregar formulário de endereço
$('#createModal').on('show.bs.modal', function (event) {

    var button = $(event.relatedTarget);
    var url = button.data('url');

    $('#modalContentCreate').load(url);
});


// Salvar endereço via AJAX
$(document).on('submit', '#addressForm', function (event) {

    event.preventDefault();

    var form = $(this);

    $.ajax({
        url: form.attr('action') || window.location.href,
        type: 'POST',
        data: form.serialize(),

        success: function (response) {

            var option = new Option(
                response.description,
                response.id,
                true,
                true
            );

            $('#id_address')
                .append(option)
                .trigger('change');

            $('#createModal').modal('hide');
            console.log('sucesso')
        },

        error: function (xhr) {

            $('#modalContentCreate').html(xhr.responseText);
            console.log('erro')

        }
    });

});


 //MASK CNPJ
 $(document).ready(function () {
     $('[data-mask]').each(function () {
         $(this).mask($(this).attr('data-mask'));
     });
 });
