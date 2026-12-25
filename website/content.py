"""All text on the website lives here. Edit this file, then run `python3 website/build.py`."""

BASE_URL = "https://mati-tech.onrender.com"

PERSON = {
    "name_en": "Matiullah Aziz",
    "name_ru": "Матиулла Азиз",
    "email": "azizmatiullah@yahoo.com",
    "phone": "+7 968 469-48-73",
    "phone_href": "+79684694873",
    "github": "https://github.com/mati-tech",
    "linkedin": "https://www.linkedin.com/in/mati-tech/",
    "x": "https://x.com/mati_aziz2127",
    "instagram": "https://www.instagram.com/mati.aziz2/",
    "cv": "/files/Matiullah_Aziz_CV.pdf",
}

GH = "https://github.com/mati-tech/"

# Projects: same order and links for both languages; text per language.
PROJECTS = [
    {
        "key": "btc",
        "stack": ["Python", "FastAPI", "scikit-learn", "PostgreSQL", "Flutter Web", "Docker"],
        "links": [("github", GH + "btc-forecast-app")],
        "featured": True,
        "en": {
            "title": "BTC Forecast App",
            "tag": "Machine learning · Full stack",
            "text": "Estimates whether Bitcoin will be higher or lower after 1 hour, 4 hours, 1 day and 1 week, "
                    "with probabilities and a live track record. The server syncs market data from Binance every hour, "
                    "trains models with walk-forward validation, detects market regimes and shows “no signal” "
                    "when a model is no better than chance.",
        },
        "ru": {
            "title": "BTC Forecast App",
            "tag": "Машинное обучение · Full stack",
            "text": "Оценивает, будет ли Bitcoin выше или ниже через 1 час, 4 часа, 1 день и 1 неделю, с вероятностями "
                    "и живой статистикой прогнозов. Сервер каждый час загружает данные с Binance, обучает модели с "
                    "walk-forward-валидацией, определяет режим рынка и показывает «нет сигнала», когда модель не лучше случайности.",
        },
    },
    {
        "key": "nova",
        "stack": ["Next.js", "React", "Supabase", "Tailwind CSS", "PWA"],
        "links": [("demo", "https://nova-store-p1x4.onrender.com"), ("github", GH + "nova_store")],
        "featured": True,
        "en": {
            "title": "Nova Market",
            "tag": "Web app · PWA · Client project",
            "text": "Website and installable app for an oriental and halal supermarket in Schiltigheim, France: "
                    "catalogue, search, basket and Click & Collect orders without an account, plus an admin "
                    "dashboard for orders, products, stock and opening hours.",
            "status": "In development",
        },
        "ru": {
            "title": "Nova Market",
            "tag": "Веб-приложение · PWA · Заказ клиента",
            "text": "Сайт и устанавливаемое приложение для восточного халяль-супермаркета в Шильтигайме (Франция): "
                    "каталог, поиск, корзина и заказ Click & Collect без регистрации, а также админ-панель для "
                    "заказов, товаров, остатков и часов работы.",
            "status": "В разработке",
        },
    },
    {
        "key": "jobs",
        "stack": ["Next.js", "TypeScript", "Supabase", "FastAPI", "Playwright"],
        "links": [("demo", "https://mati-tech-jobs-web-4brd.onrender.com"), ("github", GH + "mati-tech-job")],
        "featured": True,
        "en": {
            "title": "Mati-Tech Jobs",
            "tag": "Web app · Career tools",
            "text": "A job-search workspace for IT roles: collects vacancies from employer boards (Greenhouse, Lever), "
                    "explains how well each job fits your profile, keeps a private CV library and tracks every "
                    "application with status history and next steps.",
            "status": "In development",
        },
        "ru": {
            "title": "Mati-Tech Jobs",
            "tag": "Веб-приложение · Поиск работы",
            "text": "Рабочее пространство для поиска работы в IT: собирает вакансии с карьерных площадок работодателей "
                    "(Greenhouse, Lever), объясняет, насколько вакансия подходит профилю, хранит библиотеку резюме и "
                    "ведёт каждый отклик с историей статусов и следующими шагами.",
            "status": "В разработке",
        },
    },
    {
        "key": "bitcollector",
        "stack": ["Kotlin", "MVVM", "Room", "Retrofit", "Ktor", "PostgreSQL", "JWT", "Docker"],
        "links": [("github", GH + "BitCollector"), ("server", GH + "BitCollectorServer")],
        "featured": True,
        "en": {
            "title": "BitCollector",
            "tag": "Android · Backend",
            "text": "Crypto position tracker for dollar-cost averaging: record buy and sell trades and see the average "
                    "entry price and live profit/loss from MEXC prices. Own Ktor server with JWT authentication and "
                    "PostgreSQL, deployed in Docker.",
        },
        "ru": {
            "title": "BitCollector",
            "tag": "Android · Backend",
            "text": "Трекер криптопозиций по стратегии DCA: сделки покупки и продажи, средняя цена входа и PnL по "
                    "актуальным ценам MEXC. Собственный сервер на Ktor с JWT-аутентификацией и PostgreSQL, развёрнут в Docker.",
        },
    },
    {
        "key": "alertbot",
        "stack": ["Python", "python-telegram-bot", "FastAPI", "asyncpg", "PostgreSQL", "Docker"],
        "links": [("github", GH + "alert_bot")],
        "featured": True,
        "en": {
            "title": "Crypto Alert Bot",
            "tag": "Python · Telegram bot",
            "text": "Send a pair and a price (for example BTCUSDT 65000): the bot works out the direction, checks MEXC "
                    "prices every 5 seconds and notifies you the moment the target is hit. Alerts are managed with "
                    "inline menus; a health endpoint checks the database.",
        },
        "ru": {
            "title": "Crypto Alert Bot",
            "tag": "Python · Telegram-бот",
            "text": "Отправьте пару и цену (например, BTCUSDT 65000): бот сам определит направление, проверяет цены MEXC "
                    "каждые 5 секунд и сразу присылает уведомление. Управление алертами через inline-меню, "
                    "health-эндпоинт проверяет базу данных.",
        },
    },
    {
        "key": "academy",
        "stack": ["Python", "Starlette", "PostgreSQL"],
        "links": [("github", GH + "mati-tech-academy")],
        "featured": True,
        "en": {
            "title": "mati-tech Academy",
            "tag": "EdTech platform",
            "text": "Learning platform where teachers build courses from blocks (text, code, video, quizzes, homework) "
                    "and students follow each course like a metro line, take quizzes and get feedback. Separate roles "
                    "for admins, teachers, assistants and students.",
        },
        "ru": {
            "title": "mati-tech Academy",
            "tag": "Образовательная платформа",
            "text": "Платформа обучения: преподаватели собирают курсы из блоков (текст, код, видео, тесты, домашние "
                    "задания), а студенты проходят курс как линию метро, решают тесты и получают обратную связь. "
                    "Роли администратора, преподавателя, ассистента и студента.",
        },
    },
    {
        "key": "turtlebot",
        "stack": ["ROS2", "Python", "Gazebo", "RTAB-Map", "LLM"],
        "links": [],
        "featured": True,
        "en": {
            "title": "Hierarchical navigation for TurtleBot3",
            "tag": "Robotics · M.Sc. coursework",
            "text": "LLM task planning, D* path planning and LQR control on an RTAB-Map SLAM map with a SigLIP2-based "
                    "semantic layer, demonstrated in the Gazebo simulator.",
        },
        "ru": {
            "title": "Иерархическая навигация TurtleBot3",
            "tag": "Робототехника · Магистратура",
            "text": "Планирование задач через LLM, построение пути алгоритмом D* и управление LQR на карте RTAB-Map SLAM "
                    "с семантическим слоем на основе SigLIP2; демонстрация в симуляторе Gazebo.",
        },
    },
    {
        "key": "robot",
        "stack": ["Flutter", "ROS2", "Python", "LLM"],
        "links": [],
        "featured": True,
        "en": {
            "title": "Remote robot control",
            "tag": "Robotics · M.Sc. project",
            "text": "Control a robot with natural-language commands from a mobile app: app → server with an LLM → robot, "
                    "with a live camera stream from the robot and safe behaviour on unstable networks.",
            "status": "In development",
        },
        "ru": {
            "title": "Удалённое управление роботом",
            "tag": "Робототехника · Магистерский проект",
            "text": "Управление роботом командами на естественном языке из мобильного приложения: приложение → сервер "
                    "с LLM → робот, с видео с камеры робота в реальном времени и безопасной работой при нестабильной сети.",
            "status": "В разработке",
        },
    },
    {
        "key": "storely",
        "stack": ["Kotlin", "Android", "Ktor", "PostgreSQL"],
        "links": [("demo", "https://drive.google.com/file/d/19Bj_zPsiaPd3TPvE2pSKVc58T1ta-Dch/view?usp=sharing")],
        "featured": True,
        "en": {
            "title": "Storely",
            "tag": "Android · Bachelor's thesis",
            "text": "Android marketplace app for electronics with a product catalogue, cart and payment integration. "
                    "My bachelor's thesis at MIREA, graded Excellent.",
        },
        "ru": {
            "title": "Storely",
            "tag": "Android · Дипломная работа",
            "text": "Android-приложение интернет-магазина электроники: каталог, корзина и интеграция оплаты. "
                    "Моя выпускная работа бакалавриата в МИРЭА, оценка «отлично».",
        },
    },
    {
        "key": "feed",
        "stack": ["Kotlin", "Android", "News API"],
        "links": [("demo", "https://drive.google.com/drive/folders/1OK3up-OsueVTNnyTQ6IR4m3i_gQghDB7?usp=sharing")],
        "featured": False,
        "en": {"title": "The Feed", "tag": "Android", "text": "News app with real-time news from around the world."},
        "ru": {"title": "The Feed", "tag": "Android", "text": "Новостное приложение с новостями со всего мира в реальном времени."},
    },
    {
        "key": "masa",
        "stack": ["Kotlin", "Java", "Android", "Room"],
        "links": [("demo", "https://drive.google.com/drive/folders/1741_te43MjSY5IntX61fTLOzFxN7iArp?usp=sharing")],
        "featured": False,
        "en": {"title": "MASA Learning", "tag": "Android · EdTech",
               "text": "Language-learning app for students and teachers with English courses, progress tracking and classrooms."},
        "ru": {"title": "MASA Learning", "tag": "Android · EdTech",
               "text": "Приложение для изучения языков: курсы английского, отслеживание прогресса и виртуальные классы."},
    },
]

CERTS = [
    ("samsung", {"en": ("Kotlin Mobile Development", "Samsung IT Academy · July 2024"),
                 "ru": ("Kotlin Mobile Development", "Samsung IT Academy · июль 2024")}),
    ("innopolis", {"en": ("Mobile development competency assessment", "Innopolis University · 2024"),
                   "ru": ("Ассесмент по разработке мобильных приложений", "Университет Иннополис · 2024")}),
    ("200", {"en": ("Top-200 students of the Youth Capital", "“Student of the Year”, Moscow · 2024"),
             "ru": ("Топ-200 студенчества Молодёжной столицы", "Конкурс «Студент года», Москва · 2024")}),
    ("yandex", {"en": ("Yet another Conference on Education", "Yandex · 2025"),
                "ru": ("Yet another Conference on Education", "Яндекс · 2025")}),
    ("hse", {"en": ("“Young Media” research conference", "HSE University · December 2024"),
             "ru": ("Научно-практическая конференция «Молодые медиа»", "НИУ ВШЭ · декабрь 2024")}),
    ("thanks_imo", {"en": ("Letter of gratitude for supporting international students", "RTU MIREA · 2023"),
                    "ru": ("Благодарность за помощь иностранным студентам", "РТУ МИРЭА · 2023")}),
    ("english", {"en": ("EF SET English Certificate — C1 Advanced", "EF SET · June 2022"),
                 "ru": ("Сертификат EF SET по английскому — C1", "EF SET · июнь 2022")}),
]

SKILLS = {
    "en": [
        ("Backend", ["Python", "FastAPI", "asyncio", "Kotlin", "Ktor", "Java", "REST APIs", "JWT"]),
        ("Mobile", ["Android SDK", "Jetpack Compose", "MVVM", "Coroutines", "Room", "Retrofit", "Flutter", "Dart"]),
        ("Web", ["Next.js", "Supabase", "HTML & CSS", "PWA"]),
        ("Data & ML", ["PostgreSQL", "MySQL", "SQLite", "MongoDB", "scikit-learn", "LSTM / Transformer"]),
        ("DevOps & tools", ["Docker", "Git & GitHub", "CI/CD", "Linux", "Render", "Postman", "Figma"]),
        ("Robotics", ["ROS2", "Gazebo", "SLAM", "TurtleBot3"]),
    ],
    "ru": [
        ("Backend", ["Python", "FastAPI", "asyncio", "Kotlin", "Ktor", "Java", "REST API", "JWT"]),
        ("Мобильная разработка", ["Android SDK", "Jetpack Compose", "MVVM", "Coroutines", "Room", "Retrofit", "Flutter", "Dart"]),
        ("Веб", ["Next.js", "Supabase", "HTML и CSS", "PWA"]),
        ("Данные и ML", ["PostgreSQL", "MySQL", "SQLite", "MongoDB", "scikit-learn", "LSTM / Transformer"]),
        ("DevOps и инструменты", ["Docker", "Git и GitHub", "CI/CD", "Linux", "Render", "Postman", "Figma"]),
        ("Робототехника", ["ROS2", "Gazebo", "SLAM", "TurtleBot3"]),
    ],
}

T = {
    "en": {
        "lang": "en",
        "path": "/",
        "title": "Matiullah Aziz — Software Engineer in Moscow | Python, Kotlin, Android, Flutter",
        "description": "Matiullah Aziz (mati-tech) is a software engineer in Moscow building Python and Kotlin backends, "
                       "Android and Flutter apps and web platforms. Projects, CV and contacts.",
        "name": PERSON["name_en"],
        "nav": [("about", "About"), ("projects", "Projects"), ("experience", "Experience"),
                ("education", "Education"), ("certificates", "Certificates"), ("contact", "Contact")],
        "switch": ("/ru/", "RU", "Русская версия"),
        "eyebrow": "Software Engineer · Moscow, Russia",
        "lead": "I build backend services in Python and Kotlin, Android and Flutter apps, and web platforms — "
                "from the first design to deployment.",
        "open": "Open to Junior/Middle Backend (Python) and Android roles — Moscow, remote, or Germany (EU Blue Card).",
        "cta_cv": "Download CV",
        "cta_contact": "Contact me",
        "facts": [("2022", "building products at mati-tech"), ("B.Sc.", "Software Engineering, MIREA"),
                  ("M.Sc.", "Applied Informatics, RUDN"), ("Top-200", "students of Moscow, 2024")],
        "about_h": "About me",
        "about": [
            "I'm a full-stack software engineer based in Moscow. Since 2022 I have run mati-tech, my own software studio, "
            "where I design, build and deploy complete products: REST APIs with FastAPI and Ktor on PostgreSQL, native "
            "Android apps in Kotlin, cross-platform apps in Flutter and modern web apps.",
            "I graduated in Software Engineering from MIREA – Russian Technological University in 2026 (thesis graded "
            "Excellent) and I'm now studying for an M.Sc. in Applied Informatics at RUDN University, with a focus on "
            "machine learning and robotics. I speak Dari/Persian, English and Russian.",
        ],
        "services_h": "What I can build for you",
        "services_sub": "Through mati-tech I take on projects for businesses and startups.",
        "services": [
            ("Backend & APIs", "REST APIs with FastAPI and Ktor, PostgreSQL databases, authentication, background jobs and Docker deployment."),
            ("Mobile apps", "Native Android apps in Kotlin (MVVM, Room, Retrofit) and cross-platform apps in Flutter."),
            ("Web apps & PWAs", "Fast websites, online stores and dashboards that can be installed like an app."),
            ("Data & AI", "Forecasting models, LLM integrations and Telegram bots that automate routine work."),
        ],
        "projects_h": "Projects",
        "projects_sub": "A selection of products I have designed and built.",
        "more_h": "Earlier Android projects",
        "link": {"github": "Code", "demo": "Live demo", "server": "Server code"},
        "experience_h": "Experience",
        "experience": [
            ("Founder & Full-Stack Developer", "mati-tech, own software studio · Moscow", "09/2022 – present", [
                "Build Android apps in Kotlin (MVVM, Coroutines, Room, Retrofit, Jetpack Navigation) and cross-platform apps in Flutter.",
                "Design and build REST APIs with Ktor and FastAPI on PostgreSQL: JWT authentication, BCrypt hashing, Exposed ORM, asyncpg.",
                "Containerise services with Docker and deploy them on Render with managed PostgreSQL.",
                "Integrate external APIs (MEXC exchange, Telegram Bot API), background jobs and real-time notifications.",
                "Own projects end to end: requirements, UI design in Figma, development, testing, deployment and support.",
            ]),
            ("IT Support & Hardware Technician", "Roots of Peace · Tabasom Raisin Processing Factory · Kabul", "09/2018 – 08/2021", [
                "Repaired and maintained computers, configured network equipment and system security, and supported users.",
            ]),
        ],
        "education_h": "Education",
        "education": [
            ("M.Sc. Applied Informatics", "RUDN University · Moscow", "09/2026 – 07/2028",
             "Full-time. Machine learning and deep learning (LSTM, Transformer), robotics (ROS2, SLAM, Gazebo) and data analysis."),
            ("B.Sc. Software Engineering", "MIREA – Russian Technological University · Moscow", "09/2022 – 07/2026",
             "Thesis “Mobile application for an electronics online store”, graded Excellent. Data structures and algorithms, "
             "database design, microservices, mobile development, client-server applications. University rated H+ in the German anabin database."),
            ("Kotlin Mobile Development", "Samsung IT Academy · Moscow", "2023 – 2024",
             "132 academic hours; defended a graduation project (a mobile app)."),
            ("Mobile Application Development", "Innopolis University with RTU MIREA", "2023 – 2024",
             "Passed the competency assessment of the programme."),
            ("Russian language preparatory programme", "RTU MIREA · Moscow", "2021 – 2022", ""),
            ("Software engineering workshop", "Kabul University", "2019 – 2020", "Mobile applications and web services."),
        ],
        "skills_h": "Skills",
        "languages_h": "Languages",
        "languages": [("Dari / Persian", "Native"), ("English", "Fluent · EF SET C1"), ("Russian", "Upper-intermediate · B2")],
        "certs_h": "Certificates & awards",
        "certs_sub": "Tap a certificate to open it in full size.",
        "contact_h": "Let's work together",
        "contact_sub": "Have a job opening or a project? Write to me — I usually reply within a day.",
        "loc": "Moscow, Russia",
        "footer": "Matiullah Aziz · mati-tech",
        "notfound_h": "Page not found",
        "notfound_p": "This page doesn't exist. Go back to the home page.",
        "home": "Home page",
    },
    "ru": {
        "lang": "ru",
        "path": "/ru/",
        "title": "Матиулла Азиз — разработчик ПО в Москве | Python, Kotlin, Android, Flutter",
        "description": "Матиулла Азиз (mati-tech) — разработчик ПО в Москве: backend на Python и Kotlin, Android- и "
                       "Flutter-приложения, веб-сервисы. Проекты, резюме и контакты.",
        "name": PERSON["name_ru"],
        "nav": [("about", "Обо мне"), ("projects", "Проекты"), ("experience", "Опыт"),
                ("education", "Образование"), ("certificates", "Сертификаты"), ("contact", "Контакты")],
        "switch": ("/", "EN", "English version"),
        "eyebrow": "Разработчик ПО · Москва",
        "lead": "Разрабатываю backend-сервисы на Python и Kotlin, Android- и Flutter-приложения и веб-платформы — "
                "от дизайна до запуска.",
        "open": "Рассматриваю позиции Junior/Middle Backend (Python) и Android-разработчика — Москва, удалённо или Германия.",
        "cta_cv": "Скачать резюме",
        "cta_contact": "Связаться",
        "facts": [("2022", "создаю продукты в mati-tech"), ("Бакалавр", "программная инженерия, МИРЭА"),
                  ("Магистрант", "прикладная информатика, РУДН"), ("Топ-200", "студентов Москвы, 2024")],
        "about_h": "Обо мне",
        "about": [
            "Я full-stack-разработчик из Москвы. С 2022 года руковожу собственной студией mati-tech: проектирую, "
            "разрабатываю и запускаю продукты целиком — REST API на FastAPI и Ktor с PostgreSQL, нативные "
            "Android-приложения на Kotlin, кроссплатформенные приложения на Flutter и современные веб-сервисы.",
            "В 2026 году окончил бакалавриат РТУ МИРЭА по программной инженерии (дипломная работа на «отлично»), "
            "сейчас учусь в магистратуре РУДН по прикладной информатике: машинное обучение и робототехника. "
            "Говорю на дари/персидском, английском и русском.",
        ],
        "services_h": "Что я могу сделать для вас",
        "services_sub": "Через студию mati-tech беру проекты для бизнеса и стартапов.",
        "services": [
            ("Backend и API", "REST API на FastAPI и Ktor, базы данных PostgreSQL, авторизация, фоновые задачи и деплой в Docker."),
            ("Мобильные приложения", "Нативные Android-приложения на Kotlin (MVVM, Room, Retrofit) и кроссплатформенные на Flutter."),
            ("Веб-приложения и PWA", "Быстрые сайты, интернет-магазины и админ-панели, которые устанавливаются как приложение."),
            ("Данные и AI", "Модели прогнозирования, интеграция LLM и Telegram-боты для автоматизации рутины."),
        ],
        "projects_h": "Проекты",
        "projects_sub": "Продукты, которые я спроектировал и разработал.",
        "more_h": "Ранние Android-проекты",
        "link": {"github": "Код", "demo": "Демо", "server": "Код сервера"},
        "experience_h": "Опыт работы",
        "experience": [
            ("Основатель и Full-Stack-разработчик", "mati-tech, собственная студия разработки · Москва", "09.2022 — н. в.", [
                "Разрабатываю Android-приложения на Kotlin (MVVM, Coroutines, Room, Retrofit, Jetpack Navigation) и кроссплатформенные приложения на Flutter.",
                "Проектирую REST API на Ktor и FastAPI с PostgreSQL: JWT-аутентификация, BCrypt, Exposed ORM, asyncpg.",
                "Упаковываю сервисы в Docker и развёртываю на Render с управляемой PostgreSQL.",
                "Интегрирую внешние API (биржа MEXC, Telegram Bot API), фоновые задачи и уведомления в реальном времени.",
                "Веду проекты полностью: требования, дизайн в Figma, разработка, тестирование, деплой и поддержка.",
            ]),
            ("Техник по ремонту компьютерного оборудования", "Roots of PEACE · Tabasom Raisin Processing Factory · Кабул", "09.2018 — 08.2021", [
                "Обслуживание и ремонт компьютеров, настройка сетевого оборудования и безопасности, поддержка пользователей.",
            ]),
        ],
        "education_h": "Образование",
        "education": [
            ("Магистратура: прикладная информатика", "Российский университет дружбы народов (РУДН) · Москва", "09.2026 — 07.2028",
             "Очная форма. Машинное и глубокое обучение (LSTM, Transformer), робототехника (ROS2, SLAM, Gazebo), анализ данных."),
            ("Бакалавриат: программная инженерия", "РТУ МИРЭА — Российский технологический университет · Москва", "09.2022 — 07.2026",
             "Дипломная работа «Мобильное приложение для интернет-магазина электроники» — «отлично». Алгоритмы и структуры "
             "данных, проектирование БД, микросервисы, мобильная разработка, клиент-серверные приложения."),
            ("Kotlin Mobile Development", "Samsung IT Academy · Москва", "2023 — 2024",
             "132 академических часа, защита выпускного проекта (мобильное приложение)."),
            ("Разработка мобильных приложений", "Университет Иннополис совместно с РТУ МИРЭА", "2023 — 2024",
             "Пройден ассесмент по компетенциям программы."),
            ("Подготовительное отделение (русский язык)", "РТУ МИРЭА · Москва", "2021 — 2022", ""),
            ("Курс программной инженерии", "Кабульский университет", "2019 — 2020", "Мобильные приложения и веб-сервисы."),
        ],
        "skills_h": "Навыки",
        "languages_h": "Языки",
        "languages": [("Дари / персидский", "Родной"), ("Английский", "Свободный · EF SET C1"), ("Русский", "B2")],
        "certs_h": "Сертификаты и награды",
        "certs_sub": "Нажмите на сертификат, чтобы открыть его целиком.",
        "contact_h": "Давайте работать вместе",
        "contact_sub": "Есть вакансия или проект? Напишите мне — обычно отвечаю в течение дня.",
        "loc": "Москва, Россия",
        "footer": "Матиулла Азиз · mati-tech",
        "notfound_h": "Страница не найдена",
        "notfound_p": "Такой страницы нет. Вернитесь на главную.",
        "home": "На главную",
    },
}
