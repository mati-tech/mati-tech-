import 'package:jaspr/server.dart';

import 'components/sections.dart';
import 'services/directus_client.dart';

/// The home page. Content is fetched from Directus on the server (cached),
/// then rendered to plain HTML before it is sent to the browser.
class HomePage extends AsyncStatelessComponent {
  const HomePage({this.contactStatus, super.key});

  final String? contactStatus;

  @override
  Future<Component> build(BuildContext context) async {
    final content = await DirectusClient.instance.loadContent();
    final profile = content.profile;

    return div(classes: 'page', [
      Document.head(
        title: '${profile.name} – ${profile.title}',
        meta: {
          'description': profile.bio,
          'og:title': '${profile.name} – ${profile.title}',
          'og:description': profile.tagline,
          'og:type': 'website',
        },
      ),
      NavBar(name: profile.name),
      main_([
        HeaderSection(profile: profile),
        AboutSection(profile: profile),
        EducationSection(items: content.experiences),
        SkillsSection(skills: content.skills),
        CertificatesSection(certificates: content.certificates),
        ProjectsSection(projects: content.projects),
        ContactSection(profile: profile, links: content.socialLinks, status: contactStatus),
      ]),
      const FooterSection(),
    ]);
  }
}
