// Website notifications / Уведомления сайта
document.querySelectorAll('.site-toast').forEach(toast => {
    let timer;

    // Close and remove the notification
    // Закрываем и удаляем уведомление
    function closeToast() {
        if (toast.classList.contains('toast-hide')) return;

        clearTimeout(timer);
        toast.classList.add('toast-hide');

        setTimeout(() => {
            toast.remove();
        }, 500);
    }

    toast.querySelector('.toast-close')
        .addEventListener('click', closeToast);

    // Automatically close after 10 seconds
    // Автоматически закрываем через 10 секунд
    timer = setTimeout(closeToast, 10000);
});