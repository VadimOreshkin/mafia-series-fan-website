// Password visibility / Отображение пароля
document.querySelectorAll('.password-toggle').forEach(button => {

    button.addEventListener('click', () => {
        const input = button.parentElement.querySelector('input');

        if (!input) return;

        const show = input.type === 'password';

        // Show or hide the password / Показываем или скрываем пароль
        input.type = show ? 'text' : 'password';

        input.classList.toggle('password-visible', show);
        button.classList.toggle('active', show);

        // Update accessibility attributes
        // Обновляем атрибуты доступности
        button.setAttribute('aria-pressed', String(show));

        button.setAttribute(
            'aria-label',
            show ? button.dataset.hideLabel : button.dataset.showLabel
        );
    });

});