/// Plain data classes for the portfolio content.
///
/// Every class can be built from a Directus item (`fromJson`), and
/// `fallback_content.dart` holds the same data hard-coded, so the site still
/// renders when Directus is not configured or is down.
library;

class Language {
  const Language(this.name, this.level, this.proficiency);
  final String name;
  final String level;

  /// 0.0 – 1.0
  final double proficiency;

  factory Language.fromJson(Map<String, dynamic> j) => Language(
        j['name'] as String? ?? '',
        j['level'] as String? ?? '',
        (j['proficiency'] as num? ?? 0).toDouble(),
      );
}

class Profile {
  const Profile({
    required this.name,
    required this.title,
    required this.tagline,
    required this.bio,
    required this.location,
    required this.email,
    required this.phone,
    required this.cvUrl,
    required this.photoUrl,
    required this.languages,
  });

  final String name;
  final String title;
  final String tagline;
  final String bio;
  final String location;
  final String email;
  final String phone;
  final String cvUrl;
  final String photoUrl;
  final List<Language> languages;

  factory Profile.fromJson(Map<String, dynamic> j, String Function(String?) asset, Profile fb) => Profile(
        name: j['name'] as String? ?? fb.name,
        title: j['title'] as String? ?? fb.title,
        tagline: j['tagline'] as String? ?? fb.tagline,
        bio: j['bio'] as String? ?? fb.bio,
        location: j['location'] as String? ?? fb.location,
        email: j['email'] as String? ?? fb.email,
        phone: j['phone'] as String? ?? fb.phone,
        cvUrl: j['cv_url'] as String? ?? fb.cvUrl,
        photoUrl: j['photo'] != null ? asset(j['photo'] as String) : fb.photoUrl,
        languages: (j['languages'] as List?)
                ?.map((e) => Language.fromJson(Map<String, dynamic>.from(e as Map)))
                .toList() ??
            fb.languages,
      );
}

class Experience {
  const Experience(this.year, this.title, this.organization, this.description);
  final String year;
  final String title;
  final String organization;
  final String description;

  factory Experience.fromJson(Map<String, dynamic> j) => Experience(
        j['year'] as String? ?? '',
        j['title'] as String? ?? '',
        j['organization'] as String? ?? '',
        j['description'] as String? ?? '',
      );
}

class Skill {
  const Skill(this.name, this.level, this.category);
  final String name;

  /// 0 – 100
  final int level;
  final String category;

  factory Skill.fromJson(Map<String, dynamic> j) => Skill(
        j['name'] as String? ?? '',
        (j['level'] as num? ?? 0).toInt(),
        j['category'] as String? ?? '',
      );
}

class Project {
  const Project({
    required this.title,
    required this.description,
    required this.technologies,
    required this.emoji,
    required this.githubUrl,
    required this.demoUrl,
  });

  final String title;
  final String description;
  final List<String> technologies;
  final String emoji;
  final String? githubUrl;
  final String? demoUrl;

  factory Project.fromJson(Map<String, dynamic> j) => Project(
        title: j['title'] as String? ?? '',
        description: j['description'] as String? ?? '',
        technologies: (j['technologies'] as List?)?.map((e) => e.toString()).toList() ?? const [],
        emoji: j['emoji'] as String? ?? '💻',
        githubUrl: j['github_url'] as String?,
        demoUrl: j['demo_url'] as String?,
      );
}

class Certificate {
  const Certificate(this.title, this.issuedBy, this.date, this.imageUrl);
  final String title;
  final String issuedBy;
  final String date;
  final String imageUrl;

  factory Certificate.fromJson(Map<String, dynamic> j, String Function(String?) asset) => Certificate(
        j['title'] as String? ?? '',
        j['issued_by'] as String? ?? '',
        j['date'] as String? ?? '',
        // An uploaded Directus file wins; otherwise a path under site/web.
        j['image'] != null ? asset(j['image'] as String) : (j['image_path'] as String? ?? ''),
      );
}

class SocialLink {
  const SocialLink(this.label, this.url);
  final String label;
  final String url;

  factory SocialLink.fromJson(Map<String, dynamic> j) =>
      SocialLink(j['label'] as String? ?? '', j['url'] as String? ?? '');
}

class SiteContent {
  const SiteContent({
    required this.profile,
    required this.experiences,
    required this.skills,
    required this.projects,
    required this.certificates,
    required this.socialLinks,
  });

  final Profile profile;
  final List<Experience> experiences;
  final List<Skill> skills;
  final List<Project> projects;
  final List<Certificate> certificates;
  final List<SocialLink> socialLinks;
}
