import 'models.dart';

/// Content copied from the Flutter app. Used when Directus is not configured
/// or unreachable, and by `tool/seed_directus.dart` to fill Directus the first time.
const fallbackContent = SiteContent(
  profile: Profile(
    name: 'Matiullah Aziz',
    title: 'Full Stack Developer & Software Engineer',
    tagline: 'Passionate Developer Creating Digital Experiences',
    bio: 'I am a passionate and versatile Full-Stack Software Engineer with specialized expertise in building '
        'intelligent, end-to-end systems that integrate sophisticated AI with robust mobile and web platforms. '
        'My development core is powered by Python, Dart, Java and Kotlin, which I leverage to architect and '
        'implement solutions across the entire technology stack.',
    location: 'Moscow, Russia',
    email: 'azizmatiullah@yahoo.com',
    phone: '+7 (968) 469-4873',
    cvUrl: 'https://drive.google.com/file/d/1xVRp8KqrrtDZRz3-a0Tv8kcuk53XXBY6/view?usp=sharing',
    photoUrl: '/images/profile.jpg',
    languages: [
      Language('Persian/Dari', 'Native', 1.0),
      Language('English', 'Fluent', 0.85),
      Language('Russian', 'Intermediate', 0.8),
    ],
  ),
  experiences: [
    Experience('2025', 'Flutter Development', 'Flutter Dev',
        'Completed a comprehensive Flutter development course with hands-on project experience. Built multiple '
            'cross-platform mobile applications using Dart, implementing state management, responsive UI design, '
            'and Firebase integration in final projects.'),
    Experience('2023 - 2024', 'Kotlin Mobile Development, Samsung Academy, Moscow', 'Samsung Innovation Campus',
        "Mastered Kotlin for mobile development through Samsung's specialized academy. Developed a strong "
            'foundation in building native Android applications, focusing on UI/UX design, architecture patterns, '
            'and performance optimization.'),
    Experience('2023', 'Mobile Application Development', 'Innopolis University',
        'Successfully passed a skills assessment in mobile development, validating practical competencies and '
            'knowledge in the field. The program was conducted in partnership with MIREA - Russian Technological '
            'University.'),
    Experience('2022 - Present', 'Bachelor of Software Engineering', 'MIREA - Russian Technological University',
        'Comprehensive software engineering education covering modern technologies and methodologies. '
            'Programming languages: C++, Python, Java, Kotlin, Dart/Flutter. Database systems: SQL (PostgreSQL, '
            'MySQL), NoSQL (Cassandra, MongoDB). Mobile development: Android app development with Kotlin and '
            'Flutter. Web technologies: Full-stack web development. Advanced topics: IoT systems, Microservices '
            'architecture, DevOps practices, Project management methodologies, System administration, and '
            'Software engineering principles.'),
    Experience('2021 - 2022', 'Russian Language Diploma', 'MIREA - Russian Technological University',
        'One-year intensive Russian language program focusing on comprehensive language skills and cultural '
            'understanding for academic success in Russia.'),
    Experience('2020 - 2021', 'Computer Technician', 'Roots of Peace',
        'Provided technical support and maintenance for computer systems and networks. Collaborated with a '
            'dedicated team to ensure optimal IT infrastructure performance and supported organizational operations.'),
    Experience('2019 - 2020', 'Software Engineer', 'Kabul University',
        '1 year workshop in Software engineering, focus on mobile applications and web services.'),
    Experience('2007 - 2019', 'High School Diploma', 'KEN Private School',
        'Graduated with honors, achieving outstanding academic performance with a GPA of 3.9/4.0 (98.6%). '
            'Developed strong foundational knowledge and academic discipline.'),
  ],
  skills: [
    Skill('Flutter(Dart)', 95, 'Mobile/Web'),
    Skill('Android(Kotlin/Java)', 90, 'Mobile'),
    Skill('Java', 90, 'Programming/Backend'),
    Skill('Kotlin', 90, 'Programming/Backend'),
    Skill('Ktor/SpringBoot', 90, 'Backend'),
    Skill('Git', 95, 'Tools'),
    Skill('Python', 90, 'Programming'),
    Skill('C++', 85, 'Programming'),
    Skill('UI/UX Design', 89, 'Design/Figma'),
    Skill('Postgres', 95, 'Database/SQL'),
    Skill('Mysql', 90, 'Database/SQL'),
    Skill('FastApi', 95, 'Backend'),
    Skill('Docker', 89, 'DevOps'),
    Skill('CI/CD', 92, 'DevOps'),
    Skill('Cassandra/Mongodb', 90, 'NoSQL'),
  ],
  projects: [
    Project(
      title: 'Storely App',
      description:
          'A full-featured mobile shopping application for electronics with payment integration and real-time inventory.',
      technologies: ['Kotlin', 'Ktor', 'Postgres'],
      emoji: '💻',
      githubUrl: 'https://github.com/mati-tech/Storely',
      demoUrl: 'https://drive.google.com/file/d/19Bj_zPsiaPd3TPvE2pSKVc58T1ta-Dch/view?usp=sharing',
    ),
    Project(
      title: 'The Feed',
      description: 'A news app with realtime news from all over the world.',
      technologies: ['Kotlin', 'News Api', 'Android'],
      emoji: '📰',
      githubUrl: 'https://github.com/mati-tech/The-feed',
      demoUrl: 'https://drive.google.com/drive/folders/1OK3up-OsueVTNnyTQ6IR4m3i_gQghDB7?usp=sharing',
    ),
    Project(
      title: 'MASA Learning Organization',
      description: 'Interactive language learning platform for students and teachers with English courses, '
          'progress tracking, and collaborative classrooms.',
      technologies: ['Java/Kotlin', 'Android', 'RoomDB'],
      emoji: '📚',
      githubUrl: 'https://github.com/mati-tech/masa-kotlin',
      demoUrl: 'https://drive.google.com/drive/folders/1741_te43MjSY5IntX61fTLOzFxN7iArp?usp=sharing',
    ),
    Project(
      title: 'BitCollector',
      description: 'An android app for tracking crypto positions for traders.',
      technologies: ['Kotlin', 'Android', 'Sqlite'],
      emoji: '📈',
      githubUrl: 'https://github.com/mati-tech/BitCollector',
      demoUrl: 'https://drive.google.com/drive/folders/19ue3OVvjaJRBH6zN89LQXH221t7ABz1s?usp=sharing',
    ),
    Project(
      title: 'Alert Bot',
      description: 'A telegram bot for sending Alerts on a specific price for a crypto pair!',
      technologies: ['Python3', 'PostgreSQL', 'FastApi'],
      emoji: '✍️',
      githubUrl: 'https://github.com/mati-tech/alert_bot',
      demoUrl: 'https://drive.google.com/drive/folders/12MRxPLLXNjsJC7BAgaEVscNLUwKW81wB?usp=sharing',
    ),
  ],
  certificates: [
    Certificate('Mobile Developer Diploma from Samsung Academy', 'Samsung Academy, Moscow', '2024', '/images/samsung.png'),
    Certificate('Mobile Developer Diploma from Innopolis University', 'Innopolis University, Russia', '2024',
        '/images/innopolis.png'),
    Certificate('Top 200 international students of Moscow in 2024', 'Moscow, Russia', '2024', '/images/200.png'),
    Certificate('Yandex dev certificate', 'Yandex, Moscow', '2025', '/images/yandex.png'),
    Certificate('English Language Certificate', 'efset.org', '2022', '/images/english.png'),
  ],
  socialLinks: [
    SocialLink('LinkedIn', 'https://www.linkedin.com/in/mati-tech/'),
    SocialLink('GitHub', 'https://github.com/mati-tech'),
    SocialLink('Twitter', 'https://x.com/mati_aziz2127'),
    SocialLink('Instagram', 'https://www.instagram.com/mati.aziz2/'),
    SocialLink('Portfolio', 'https://mati-tech.info'),
  ],
);
