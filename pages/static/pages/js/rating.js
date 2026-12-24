(() => {
    const form = document.getElementById('rating-form');

    if (!form) return;

    const popup = document.getElementById('rating-popup');
    const toggle = document.getElementById('rating-toggle');
    const close = document.getElementById('rating-close');
    const buttons = form.querySelectorAll('[data-score]');
    const stars = form.querySelector('.rating-stars');

    let currentScore = Number(form.dataset.userScore);

    // Highlight selected stars / Подсвечиваем выбранные звёзды
    function paintStars(score) {
        buttons.forEach(button => {
            const active = Number(button.dataset.score) <= score;

            button.querySelector('.star-symbol').textContent =
                active ? '★' : '☆';
        });
    }

    // Open or close the popup / Открываем или закрываем окно
    function setPopup(open) {
        popup.hidden = !open;
        toggle.setAttribute('aria-expanded', String(open));
    }

    paintStars(currentScore);

    toggle.addEventListener('click', () => {
        setPopup(popup.hidden);
    });

    close.addEventListener('click', () => setPopup(false));

    stars.addEventListener('mouseleave', () => {
        paintStars(currentScore);
    });

    document.addEventListener('keydown', event => {
        if (event.key === 'Escape') setPopup(false);
    });

    buttons.forEach(button => {

        button.addEventListener('mouseenter', () => {
            paintStars(Number(button.dataset.score));
        });

        // Save the rating without reloading the page
        // Сохраняем оценку без перезагрузки страницы
        button.addEventListener('click', async () => {
            const formData = new FormData(form);

            formData.append('score', button.dataset.score);
            buttons.forEach(btn => btn.disabled = true);

            try {
                const response = await fetch(form.action, {
                    method: 'POST',
                    body: formData
                });

                if (!response.ok) {
                    throw new Error('Rating request failed');
                }

                const data = await response.json();

                currentScore = data.score;

                // Update the displayed rating statistics
                // Обновляем статистику оценок на странице
                document.getElementById('rating-average').textContent =
                    data.average.toLocaleString(
                        document.documentElement.lang || 'en',
                        {
                            minimumFractionDigits: 1,
                            maximumFractionDigits: 1
                        }
                    );

                document.getElementById('rating-total').textContent =
                    data.total;

                document.getElementById('user-score').textContent =
                    data.score + '/10';

                document.getElementById('personal-star').textContent = '★';

                setPopup(false);

            } catch (error) {
                alert(form.dataset.error);

            } finally {
                buttons.forEach(btn => btn.disabled = false);
                paintStars(currentScore);
            }
        });
    });
})();