(() => {
    const commentForm = document.getElementById('comment-form');
    const commentsList = document.getElementById('comments-list');
    const commentsCount = document.getElementById('comments-count');

    const section = document.querySelector('.comments-section');

    if (!section || !commentsList || !commentsCount) return;

    // URLs and translations from Django / Адреса и переводы из Django
    const translations = section.dataset;
    const deleteUrlTemplate = translations.deleteUrl;
    const editUrlTemplate = translations.editUrl;


    // Update comment count / Обновление количества комментариев
    function updateCount() {
        const count = commentsList.querySelectorAll('.comment-item').length;

        commentsCount.textContent = count;

        document.getElementById('no-comments')?.remove();

        if (count === 0) {
            const empty = document.createElement('p');
            empty.id = 'no-comments';
            empty.textContent = translations.noComments;
            commentsList.append(empty);
        }
    }


    function getCsrfToken() {
        return commentForm.querySelector(
            '[name="csrfmiddlewaretoken"]'
        ).value;
    }


    // Send a request to the server / Отправка запроса серверу
    async function sendRequest(url, formData = null) {
        const response = await fetch(url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': getCsrfToken()
            },
            body: formData
        });

        if (!response.ok) {
            throw new Error('Request failed');
        }

        return await response.json();
    }


    // Create a button / Создание кнопки
    function createButton(label, className) {
        const button = document.createElement('button');

        button.type = 'button';
        button.textContent = label;
        button.className = className;

        return button;
    }


    // Render a new comment / Создание нового комментария в интерфейсе
    function createComment(data) {
        const comment = document.createElement('div');
        comment.className = 'comment-item';
        comment.dataset.id = data.id;

        const username = document.createElement('p');
        username.textContent = data.username;

        const text = document.createElement('p');
        text.className = 'comment-text';
        text.textContent = data.text;

        const date = document.createElement('p');
        date.textContent = new Date(data.created_at).toLocaleString(
            document.documentElement.lang || undefined
        );

        comment.append(username, text, date);

        if (!data.parent_id) {
            const replyButton = createButton(
                translations.reply, 'reply-comment'
            );

            comment.append(replyButton);
        }

        const editButton = createButton(
            translations.edit, 'edit-comment'
        );

        editButton.dataset.url = editUrlTemplate.replace(
            '/0/edit/',
            `/${data.id}/edit/`
        );

        const deleteButton = createButton(
            translations.delete, 'delete-comment'
        );

        deleteButton.dataset.url = deleteUrlTemplate.replace(
            '/0/delete/',
            `/${data.id}/delete/`
        );

        comment.append(editButton, deleteButton);

        if (!data.parent_id) {
            const replies = document.createElement('div');
            replies.className = 'comment-replies';

            comment.append(replies);
        }

        return comment;
    }


    // Post a root comment / Публикация основного комментария
    if (commentForm) {
        commentForm.addEventListener('submit', async event => {
            event.preventDefault();

            const button = commentForm.querySelector(
                'button[type="submit"]'
            );

            button.disabled = true;

            try {
                const data = await sendRequest(
                    commentForm.action,
                    new FormData(commentForm)
                );

                commentsList.prepend(createComment(data));

                commentForm.reset();
                updateCount();

            } catch (error) {
                alert(translations.postError);

            } finally {
                button.disabled = false;
            }
        });
    }


    // Post a reply / Публикация ответа
    commentsList.addEventListener('click', event => {
        const button = event.target.closest('.reply-comment');

        if (!button || !commentForm) {
            return;
        }

        const comment = button.closest('.comment-item');

        if (comment.querySelector('.reply-form')) {
            return;
        }

        const form = document.createElement('form');
        form.className = 'reply-form';

        const textarea = document.createElement('textarea');
        textarea.name = 'text';
        textarea.placeholder = translations.writeReply;
        textarea.maxLength = 2000;
        textarea.required = true;

        const submit = createButton(
            translations.postReply, 'submit-reply'
        );

        submit.type = 'submit';

        const cancel = createButton(
            translations.cancel, 'cancel-reply'
        );

        form.append(textarea, submit, cancel);

        button.hidden = true;
        button.after(form);

        textarea.focus();

        function closeForm() {
            form.remove();
            button.hidden = false;
        }

        cancel.addEventListener('click', closeForm);

        form.addEventListener('submit', async event => {
            event.preventDefault();

            const formData = new FormData(form);

            formData.append('parent_id', comment.dataset.id);

            submit.disabled = true;
            cancel.disabled = true;

            try {
                const data = await sendRequest(
                    commentForm.action,
                    formData
                );

                comment.querySelector('.comment-replies')
                    .append(createComment(data));

                closeForm();
                updateCount();

            } catch (error) {
                alert(translations.replyError);

            } finally {
                submit.disabled = false;
                cancel.disabled = false;
            }
        });
    });


    // Delete a comment or reply / Удаление комментария или ответа
    commentsList.addEventListener('click', async event => {
        const button = event.target.closest('.delete-comment');

        if (!button || !commentForm) {
            return;
        }

        const comment = button.closest('.comment-item');

        const message = comment.querySelector('.comment-replies .comment-item')
            ? translations.confirmDeleteReplies
            : translations.confirmDelete;

        if (!confirm(message)) {
            return;
        }

        button.disabled = true;

        try {
            const data = await sendRequest(button.dataset.url);

            if (data.success) {
                comment.remove();
                updateCount();
            }

        } catch (error) {
            alert(translations.deleteError);

        } finally {
            button.disabled = false;
        }
    });


    // Edit a comment or reply / Редактирование комментария или ответа
    commentsList.addEventListener('click', event => {
        const button = event.target.closest('.edit-comment');

        if (!button || !commentForm) {
            return;
        }

        const comment = button.closest('.comment-item');
        const text = comment.querySelector(':scope > .comment-text');

        const deleteButton = comment.querySelector(
            ':scope > .delete-comment'
        );

        if (comment.querySelector(':scope > .edit-form')) {
            return;
        }

        const form = document.createElement('form');
        form.className = 'edit-form';

        const textarea = document.createElement('textarea');
        textarea.name = 'text';
        textarea.value = text.textContent;
        textarea.maxLength = 2000;
        textarea.required = true;

        const save = createButton(
            translations.save, 'save-comment'
        );

        save.type = 'submit';

        const cancel = createButton(
            translations.cancel, 'cancel-edit'
        );

        form.append(textarea, save, cancel);

        text.hidden = true;
        button.hidden = true;
        deleteButton.hidden = true;

        text.after(form);
        textarea.focus();

        function closeEditor() {
            form.remove();

            text.hidden = false;
            button.hidden = false;
            deleteButton.hidden = false;
        }

        cancel.addEventListener('click', closeEditor);

        form.addEventListener('submit', async event => {
            event.preventDefault();

            save.disabled = true;
            cancel.disabled = true;

            try {
                const data = await sendRequest(
                    button.dataset.url,
                    new FormData(form)
                );

                if (data.success) {
                    text.textContent = data.text;
                    closeEditor();
                }

            } catch (error) {
                alert(translations.editError);

            } finally {
                save.disabled = false;
                cancel.disabled = false;
            }
        });
    });


    // Manage the comment input / Управление полем ввода комментария
    if (commentForm) {
        const textarea = commentForm.querySelector('textarea');
        const cancelButton = commentForm.querySelector('.cancel-comment');

        const submitButton = commentForm.querySelector(
            'button[type="submit"]'
        );

        function updateInput() {
            submitButton.disabled = !textarea.value.trim();

            textarea.style.height = '0px';
            textarea.style.height = Math.max(
                32, textarea.scrollHeight + 2
            ) + 'px';
        }

        textarea.addEventListener('focus', () => {
            commentForm.classList.add('is-active');
        });

        textarea.addEventListener('input', updateInput);

        cancelButton.addEventListener('click', () => {
            commentForm.reset();
            textarea.blur();
            commentForm.classList.remove('is-active');
            updateInput();
        });

        commentForm.addEventListener('reset', () => {
            setTimeout(() => {
                commentForm.classList.remove('is-active');
                updateInput();
            }, 0);
        });

        updateInput();
    }

    updateCount();
})();