import 'package:jaspr/jaspr.dart';

import '../data/models.dart';

/// All page sections. They are plain server-rendered HTML (no client JS),
/// which is what makes the site crawlable by search engines.
///
/// Styling lives in web/styles.css; class names here match that file.

Component _t(String s) => Component.text(s);

class NavBar extends StatelessComponent {
  const NavBar({required this.name, super.key});
  final String name;

  static const _links = {
    'About': '#about',
    'Education': '#education',
    'Skills': '#skills',
    'Certifications': '#certificates',
    'Projects': '#projects',
    'Contact': '#contact',
  };

  @override
  Component build(BuildContext context) {
    return nav(classes: 'nav', [
      a(href: '#top', classes: 'nav-brand', [_t("Mati's Portfolio")]),
      ul(classes: 'nav-links', [
        for (final e in _links.entries) li([a(href: e.value, [_t(e.key)])]),
      ]),
    ]);
  }
}

class HeaderSection extends StatelessComponent {
  const HeaderSection({required this.profile, super.key});
  final Profile profile;

  @override
  Component build(BuildContext context) {
    return header(id: 'top', classes: 'hero', [
      img(src: profile.photoUrl, alt: profile.name, classes: 'hero-photo'),
      h1([_t(profile.name)]),
      p(classes: 'hero-title', [_t(profile.title)]),
      div(classes: 'hero-actions', [
        a(href: profile.cvUrl, target: Target.blank, classes: 'btn', [_t('Download CV')]),
        a(href: 'mailto:${profile.email}', classes: 'btn btn-outline', [_t('Contact Me')]),
      ]),
    ]);
  }
}

class AboutSection extends StatelessComponent {
  const AboutSection({required this.profile, super.key});
  final Profile profile;

  @override
  Component build(BuildContext context) {
    return section(id: 'about', classes: 'section', [
      h2([_t('About Me')]),
      div(classes: 'about-grid', [
        div([
          p(classes: 'lead', [_t(profile.tagline)]),
          p([_t(profile.bio)]),
          dl(classes: 'info', [
            dt([_t('Location')]),
            dd([_t(profile.location)]),
            dt([_t('Email')]),
            dd([a(href: 'mailto:${profile.email}', [_t(profile.email)])]),
            dt([_t('Phone')]),
            dd([a(href: 'tel:${profile.phone.replaceAll(RegExp(r'[^+\d]'), '')}', [_t(profile.phone)])]),
          ]),
        ]),
        div(classes: 'card', [
          h3([_t('Languages')]),
          for (final l in profile.languages)
            div(classes: 'meter', [
              div(classes: 'meter-label', [
                strong([_t(l.name)]),
                span([_t(l.level)]),
              ]),
              div(classes: 'meter-track', [
                div(classes: 'meter-fill', styles: Styles(raw: {'width': '${(l.proficiency * 100).round()}%'}), []),
              ]),
            ]),
        ]),
      ]),
    ]);
  }
}

class EducationSection extends StatelessComponent {
  const EducationSection({required this.items, super.key});
  final List<Experience> items;

  @override
  Component build(BuildContext context) {
    return section(id: 'education', classes: 'section section-alt', [
      h2([_t('Education & Experience')]),
      ol(classes: 'timeline', [
        for (final e in items)
          li(classes: 'timeline-item', [
            span(classes: 'timeline-year', [_t(e.year)]),
            h3([_t(e.title)]),
            p(classes: 'muted', [_t(e.organization)]),
            p([_t(e.description)]),
          ]),
      ]),
    ]);
  }
}

class SkillsSection extends StatelessComponent {
  const SkillsSection({required this.skills, super.key});
  final List<Skill> skills;

  @override
  Component build(BuildContext context) {
    return section(id: 'skills', classes: 'section', [
      h2([_t('Skills & Technologies')]),
      div(classes: 'grid', [
        for (final s in skills)
          div(classes: 'card', [
            div(classes: 'meter-label', [
              strong([_t(s.name)]),
              span([_t('${s.level}%')]),
            ]),
            p(classes: 'muted small', [_t(s.category)]),
            div(classes: 'meter-track', [
              div(classes: 'meter-fill', styles: Styles(raw: {'width': '${s.level}%'}), []),
            ]),
          ]),
      ]),
    ]);
  }
}

class CertificatesSection extends StatelessComponent {
  const CertificatesSection({required this.certificates, super.key});
  final List<Certificate> certificates;

  @override
  Component build(BuildContext context) {
    return section(id: 'certificates', classes: 'section section-alt', [
      h2([_t('Certificates')]),
      p(classes: 'muted center', [_t('My professional certifications and achievements')]),
      div(classes: 'grid', [
        for (final c in certificates)
          figure(classes: 'card cert', [
            a(href: c.imageUrl, target: Target.blank, [
              img(src: c.imageUrl, alt: c.title, loading: MediaLoading.lazy),
            ]),
            figcaption([
              strong([_t(c.title)]),
              p(classes: 'muted small', [_t('Issued by: ${c.issuedBy} • ${c.date}')]),
            ]),
          ]),
      ]),
    ]);
  }
}

class ProjectsSection extends StatelessComponent {
  const ProjectsSection({required this.projects, super.key});
  final List<Project> projects;

  @override
  Component build(BuildContext context) {
    return section(id: 'projects', classes: 'section', [
      h2([_t('Featured Projects')]),
      div(classes: 'grid', [
        for (final p_ in projects)
          article(classes: 'card project', [
            div(classes: 'project-emoji', [_t(p_.emoji)]),
            h3([_t(p_.title)]),
            p([_t(p_.description)]),
            ul(classes: 'tags', [
              for (final t in p_.technologies) li([_t(t)]),
            ]),
            div(classes: 'project-actions', [
              if (p_.demoUrl != null && p_.demoUrl!.isNotEmpty)
                a(href: p_.demoUrl!, target: Target.blank, classes: 'btn btn-small', [_t('View Demo')]),
              if (p_.githubUrl != null && p_.githubUrl!.isNotEmpty)
                a(href: p_.githubUrl!, target: Target.blank, classes: 'btn btn-small btn-outline', [_t('GitHub')]),
            ]),
          ]),
      ]),
    ]);
  }
}

class ContactSection extends StatelessComponent {
  const ContactSection({required this.profile, required this.links, this.status, super.key});
  final Profile profile;
  final List<SocialLink> links;

  /// 'sent' or 'error' after the form posts to /api/contact and redirects back.
  final String? status;

  @override
  Component build(BuildContext context) {
    return section(id: 'contact', classes: 'section section-alt', [
      h2([_t('Get In Touch')]),
      p(classes: 'muted center', [_t("Ready to bring your ideas to life? Let's discuss your project!")]),
      div(classes: 'about-grid', [
        form(action: '/api/contact', method: FormMethod.post, classes: 'card contact-form', [
          if (status == 'sent')
            p(classes: 'notice ok', [_t('Thank you for your message. I will get back to you soon.')]),
          if (status == 'error')
            p(classes: 'notice err', [_t('Failed to send message. Please try again later.')]),
          label([_t('Full Name'), input(name: 'name', type: InputType.text, attributes: {'required': '', 'maxlength': '200'})]),
          label([_t('Email Address'), input(name: 'email', type: InputType.email, attributes: {'required': '', 'maxlength': '200'})]),
          label([_t('Subject'), input(name: 'subject', type: InputType.text, attributes: {'required': '', 'maxlength': '200'})]),
          label([
            _t('Message'),
            textarea(name: 'message', rows: 5, attributes: {'required': '', 'minlength': '10', 'maxlength': '4000'}, []),
          ]),
          button(type: ButtonType.submit, classes: 'btn', [_t('Send Message')]),
        ]),
        div(classes: 'card', [
          h3([_t('Contact Information')]),
          p(classes: 'muted', [_t('Feel free to reach out through any of these channels')]),
          dl(classes: 'info', [
            dt([_t('Email')]),
            dd([a(href: 'mailto:${profile.email}?subject=Portfolio%20Contact', [_t(profile.email)])]),
            dt([_t('Phone')]),
            dd([a(href: 'tel:${profile.phone.replaceAll(RegExp(r'[^+\d]'), '')}', [_t(profile.phone)])]),
            dt([_t('Location')]),
            dd([_t(profile.location)]),
          ]),
          h3([_t('Follow Me')]),
          ul(classes: 'tags socials', [
            for (final l in links)
              li([a(href: l.url, target: Target.blank, attributes: {'rel': 'me noopener'}, [_t(l.label)])]),
          ]),
        ]),
      ]),
    ]);
  }
}

class FooterSection extends StatelessComponent {
  const FooterSection({super.key});

  @override
  Component build(BuildContext context) {
    return footer(classes: 'footer', [
      _t('© ${DateTime.now().year} mati-tech. All rights reserved.'),
    ]);
  }
}
