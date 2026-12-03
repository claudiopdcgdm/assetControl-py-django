// SHOW MODAL DELETE
$('#deleteModal').on('show.bs.modal', loadModal);
function loadModal(event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');
    console.log('URLlll: ', url)
    $('#modalContentDelete').load(url);
}



// SHOW MODAL CREATE
$('#createModal').on('show.bs.modal', loadModalCreate);
function loadModalCreate(event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');
   
    console.log('URLlll: ', url)

    $('#modalContentCreate').load(url);
}



// //MASK CNPJ
// $(document).ready(function () {
//     $('[data-mask]').each(function () {
//         $(this).mask($(this).attr('data-mask'));
//     });
// });
