function selecionarTodos(event) {
    event.preventDefault();

    document.querySelectorAll('input[name="check"]').forEach(check => {
        check.checked = true;
    });
}

function desmarcarTodos(event) {
    event.preventDefault();

    document.querySelectorAll('input[name="check"]').forEach(check => {
        check.checked = false;
    });
}

function excluirSelecionados(event, dataUrl) {
    event.preventDefault();

    const selecionados = document.querySelectorAll(
        'input[name="check"]:checked'
    );
    const url = dataUrl.dataset.url;

    if (selecionados.length === 0) {
        alert('Selecione pelo menos um registro!');
        return;
    }

    if (confirm(`Deseja excluir ${selecionados.length} registro(s)?`)) {
        const form = document.createElement('form');

        form.method = 'POST';
        form.action = url;

        const csrf = document.querySelector('[name="csrfmiddlewaretoken"]');

        const token = document.createElement('input');
        token.type = 'hidden';
        token.name = 'csrfmiddlewaretoken';
        token.value = csrf.value;

        form.appendChild(token);

        selecionados.forEach(check => {
            const id = check.closest('td').querySelector(
                'input[name="sector_id"]'
            ).value;

            const input = document.createElement('input');
            input.type = 'hidden';
            input.name = 'ids[]';
            input.value = id;

            form.appendChild(input);
        });

        document.body.appendChild(form);
        form.submit();
    }
}