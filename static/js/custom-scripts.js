// CLICKABLE ROW (UPDATE REGISTER)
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


// --------------------------------------------------

// SHOW MODAL DELETE
$('#genericModal').on('show.bs.modal', function (event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');
    var modalTitle = button.data('modal-title')
    var modalClass = button.data('modal-class');

    console.log('URL:', url);
    console.log('Modal Title:', modalTitle);
    console.log('Modal Class:', modalClass);

    // titulo modal
    $('#genericModal .modal-title').text(modalTitle);

    // Classe dinâmica do header
    $('#genericModal .modal-header')
        .removeClass('bg-primary bg-danger bg-success bg-warning')
        .addClass(modalClass || 'bg-primary');

    
    // conteudo
    $('#modalContentGeneric').load(url);

});

// SHOW MODAL CREATE (in: id,title,url)
$('#createModal').on('show.bs.modal', function (event) {
    var button = $(event.relatedTarget);
    var url = button.data('url');
    var modalTitle = button.data('modal-title')
    
    // titulo modal
    $('#createModal .modal-title').text(modalTitle);

    console.log('URL:', url);
    console.log('TITLE:', modalTitle);

    $('#modalContentCreate').load(url);

});

// LOAD SELEC2
$(document).ready(function () {

    $('.select2').select2({
        theme: 'bootstrap4',
        width: '100%',
        placeholder: 'Pesquisar',
        closeOnSelect: false,
        allowClear: true,
        language: {
            noResults: function () {
                return 'Nenhum encontrado';
            }
        }
    });

});


// CREATE ITEM IN MODALS (BUTTON +)
let targetSelect = null;
// Identifica o select que receberá a nova opção
$(document).on('click', '[data-field-target]', function () {

    targetSelect = $(this).data('field-target');

});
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
                console.log('teste de sucesso')
                console.log(response)


                
                // $('[data-field="generic-select"]')
                //     .append(newOption)
                //     .trigger('change');
                $('#' + targetSelect)
                .append(newOption)
                .trigger('change');


                // FECHA O MODAL
                $('#createModal').modal('hide');

            } else {

                // EXIBE ERROS DE VALIDAÇÃO
                $('#createModal .modal-body').html(response);
                console.log('teste de ERRO')
                console.log(response)

            }
        }
    });

});



