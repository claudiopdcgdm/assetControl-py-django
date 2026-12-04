
//MASK CNPJ
 $(document).ready(function () {
     $('[data-mask]').each(function () {
         $(this).mask($(this).attr('data-mask'));
     });
 });

// SHOW MODAL DELETE
// $('#deleteModal').on('show.bs.modal', loadModal);
function loadModal(event) {
    var button = $(event.currentTarget);
    var url = button.data('url');
    console.log('URLlll: ', url)
    $('#modalContentDelete').load(url);
}
