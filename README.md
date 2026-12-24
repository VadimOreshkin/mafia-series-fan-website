# Mafia Series Fan Website

[English](#english) | [Русский](#русский)

## English

An unofficial bilingual fan website dedicated to the Mafia video game series, developed as a Python backend portfolio project.

The website combines informational game pages, personal reviews, character stories and interactive community features powered by Django and PostgreSQL.

### Features

- Six dedicated game pages covering the Mafia series.
- User registration with email verification.
- Email-based authentication.
- Custom user model.
- Game rating system from 1 to 10.
- Automatic calculation of average ratings and vote counts.
- Comments and threaded replies with one nesting level.
- Editing and deleting personal comments.
- Server-side validation and ownership checks.
- Dynamic ratings and comments without page reloads.
- English and Russian localization.
- Responsive desktop and mobile design.
- Django administration panel.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Django 5.2 | Web framework |
| PostgreSQL | Relational database |
| Django ORM | Database operations |
| django-allauth | Authentication and registration |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Client-side interaction |
| Fetch API | Asynchronous HTTP requests |
| JSON | Server responses and initial data |
| python-dotenv | Environment variables |
| polib | Translation compilation |
| Git | Version control |

### Backend Architecture

The project consists of two Django applications:

- `pages` — game pages, ratings, comments and replies.
- `users` — custom user model and authentication templates.

The database uses relational models, foreign keys, database constraints and server-side validation.

Each authenticated user can submit one rating per game and update it at any time. Users can edit or delete only their own comments. Deleting a parent comment also deletes its replies.

### Screenshots

#### Home page

![Home page](screenshots/home.png)

#### Game page

![Game page](screenshots/game.png)

#### Registration

![Registration](screenshots/registration.png)

#### Login

![Login](screenshots/login.png)

#### Rating system

![Rating system](screenshots/rating.png)

#### Comments and replies

![Comments and replies](screenshots/comments.png)

#### Mobile version

![Mobile version](screenshots/mobile.png)

### Project Structure

```text
mafia_fan/
├── config/
├── locale/
├── pages/
│   ├── fixtures/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── users/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   └── models.py
├── screenshots/
├── .env.example
├── .gitignore
├── compile_translations.py
├── manage.py
├── requirements.txt
└── README.md
```

### Local Installation

**Requirements:** Python 3.10 or newer and PostgreSQL.

1. Clone the repository and open the project directory.

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a PostgreSQL database named `mafia_fan`.

6. Create a `.env` file using `.env.example` as a template. Set your own secret key and PostgreSQL credentials.

7. Apply database migrations:

```bash
python manage.py migrate
```

8. Load the initial game data:

```bash
python manage.py loaddata games
```

9. Compile translations if necessary:

```bash
python compile_translations.py
```

10. Create an administrator account:

```bash
python manage.py createsuperuser
```

11. Start the development server:

```bash
python manage.py runserver
```

Website: http://127.0.0.1:8000/

Administration: http://127.0.0.1:8000/admin/

### Development Notes

- Email verification links are printed to the terminal during local development.
- Real email delivery requires additional configuration.
- Secret keys, database passwords and personal user data are excluded from the repository.
- Core functionality has been manually tested.
- Production deployment requires additional security configuration.

### Author

**Vadim Oreshkin**

Python Backend Developer portfolio project.

2026.

### Disclaimer

This is an unofficial, non-commercial educational fan project. It is not affiliated with or endorsed by 2K, Hangar 13 or Take-Two Interactive.

All game-related trademarks, artwork, characters and other copyrighted materials belong to their respective rights holders.

---

## Русский

Неофициальный двуязычный фан-сайт, посвящённый серии видеоигр Mafia, разработанный в качестве портфолио Python Backend Developer.

Проект объединяет информационные страницы игр, авторские обзоры, истории персонажей и интерактивные пользовательские функции на основе Django и PostgreSQL.

### Функциональность

- Шесть отдельных страниц игр серии Mafia.
- Регистрация с подтверждением электронной почты.
- Авторизация по электронной почте.
- Собственная модель пользователя.
- Система оценивания игр от 1 до 10.
- Автоматический расчёт средней оценки и количества голосов.
- Комментарии и ответы с одним уровнем вложенности.
- Редактирование и удаление собственных комментариев.
- Серверная валидация и проверка прав доступа.
- Оценки и комментарии без перезагрузки страницы.
- Русская и английская локализация.
- Адаптация под компьютеры и мобильные устройства.
- Административная панель Django.

### Используемые технологии

| Технология | Назначение |
|---|---|
| Python | Backend-разработка |
| Django 5.2 | Веб-фреймворк |
| PostgreSQL | Реляционная база данных |
| Django ORM | Работа с базой данных |
| django-allauth | Регистрация и авторизация |
| HTML5 | Структура страниц |
| CSS3 | Оформление и адаптивность |
| JavaScript | Взаимодействие с пользователем |
| Fetch API | Асинхронные HTTP-запросы |
| JSON | Ответы сервера и начальные данные |
| python-dotenv | Переменные окружения |
| polib | Компиляция переводов |
| Git | Контроль версий |

### Архитектура проекта

Проект состоит из двух приложений Django:

- `pages` — игровые страницы, оценки, комментарии и ответы.
- `users` — собственная модель пользователя и шаблоны авторизации.

В базе данных используются связанные модели, внешние ключи, ограничения и серверная валидация.

Каждый авторизованный пользователь может поставить одну оценку каждой игре и изменить её в любое время. Пользователи могут редактировать и удалять только собственные комментарии. При удалении родительского комментария также удаляются ответы на него.

### Скриншоты

#### Главная страница

![Главная страница](screenshots/home.png)

#### Игровая страница

![Игровая страница](screenshots/game.png)

#### Регистрация

![Регистрация](screenshots/registration.png)

#### Вход

![Вход](screenshots/login.png)

#### Система оценивания

![Система оценивания](screenshots/rating.png)

#### Комментарии и ответы

![Комментарии и ответы](screenshots/comments.png)

#### Мобильная версия

![Мобильная версия](screenshots/mobile.png)

### Локальный запуск

**Требования:** Python 3.10 или новее и PostgreSQL.

1. Клонируйте репозиторий и откройте папку проекта.

2. Создайте виртуальное окружение:

```bash
python -m venv .venv
```

3. Активируйте виртуальное окружение на Windows:

```bash
.venv\Scripts\activate
```

На Linux или macOS:

```bash
source .venv/bin/activate
```

4. Установите зависимости:

```bash
pip install -r requirements.txt
```

5. Создайте базу данных PostgreSQL с названием `mafia_fan`.

6. Создайте файл `.env` на основе `.env.example`. Укажите собственный секретный ключ и данные подключения к PostgreSQL.

7. Выполните миграции:

```bash
python manage.py migrate
```

8. Загрузите начальные данные об играх:

```bash
python manage.py loaddata games
```

9. При необходимости скомпилируйте переводы:

```bash
python compile_translations.py
```

10. Создайте администратора:

```bash
python manage.py createsuperuser
```

11. Запустите сервер разработки:

```bash
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/

Административная панель: http://127.0.0.1:8000/admin/

### Примечания

- При локальной разработке ссылки подтверждения регистрации выводятся в терминал.
- Реальная отправка электронных писем требует дополнительной настройки.
- Секретные ключи, пароли базы данных и персональные данные пользователей не публикуются.
- Основной функционал проверен вручную.
- Публикация на рабочем сервере требует дополнительной настройки безопасности.

### Автор

**Вадим Орешкин**

Проект для портфолио Python Backend Developer.

2026 год.

### Правовая информация

Данный сайт является неофициальным некоммерческим образовательным фан-проектом и не связан с компаниями 2K, Hangar 13 и Take-Two Interactive.

Все товарные знаки, игровые изображения, персонажи и другие материалы, защищённые авторским правом, принадлежат соответствующим правообладателям.