// One-time setup of the Directus schema + content.
//
//   dart run tool/seed_directus.dart <directus-url> <admin-email> <admin-password>
//
// Creates the collections the site reads (profile, experiences, skills, projects,
// certificates, social_links), grants the Public role read access to them, and
// fills them with the content from lib/data/fallback_content.dart.
// Safe to re-run: existing collections are skipped and items are only inserted
// into empty collections.
import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;
import 'package:mati_tech_site/data/fallback_content.dart';

late String base;
String token = ''; // empty until logged in

Future<void> main(List<String> args) async {
  if (args.length != 3) {
    stderr.writeln('usage: dart run tool/seed_directus.dart <url> <admin-email> <admin-password>');
    exit(64);
  }
  base = args[0].replaceAll(RegExp(r'/$'), '');
  final login = await _req('POST', '/auth/login', {'email': args[1], 'password': args[2]});
  token = (login as Map)['access_token'] as String;

  // ---- schema -------------------------------------------------------------
  Map<String, dynamic> str(String f, {String iface = 'input', bool required = false}) => {
        'field': f,
        'type': iface == 'input-multiline' ? 'text' : 'string',
        'meta': {'interface': iface, 'required': required},
      };
  Map<String, dynamic> json_(String f, String iface) => {
        'field': f,
        'type': 'json',
        'meta': {'interface': iface},
      };
  Map<String, dynamic> int_(String f) => {'field': f, 'type': 'integer', 'meta': {'interface': 'input'}};
  Map<String, dynamic> file(String f) => {
        'field': f,
        'type': 'uuid',
        'meta': {'interface': 'file-image', 'special': ['file']},
      };
  final sortField = {
    'field': 'sort',
    'type': 'integer',
    'meta': {'interface': 'input', 'hidden': true},
  };

  await _collection('profile', singleton: true, fields: [
    str('name'), str('title'), str('tagline'), str('bio', iface: 'input-multiline'),
    str('location'), str('email'), str('phone'), str('cv_url'), file('photo'),
    json_('languages', 'input-code'),
  ]);
  await _collection('experiences', fields: [
    sortField, str('year'), str('title', required: true), str('organization'),
    str('description', iface: 'input-multiline'),
  ]);
  await _collection('skills', fields: [sortField, str('name', required: true), int_('level'), str('category')]);
  await _collection('projects', fields: [
    sortField, str('title', required: true), str('description', iface: 'input-multiline'),
    json_('technologies', 'tags'), str('emoji'), str('github_url'), str('demo_url'),
  ]);
  await _collection('certificates', fields: [
    sortField, str('title', required: true), str('issued_by'), str('date'), file('image'), str('image_path'),
  ]);
  await _collection('social_links', fields: [sortField, str('label', required: true), str('url')]);

  // ---- public read access (Directus 11 policies) ----------------------------
  final policies = await _req('GET', '/policies?filter[name][_eq]=\$t:public_label&fields=id') as List;
  if (policies.isEmpty) {
    stderr.writeln('! Could not find the Public policy; grant read access manually in Settings → Access Policies.');
  } else {
    final policyId = (policies.first as Map)['id'];
    for (final c in ['profile', 'experiences', 'skills', 'projects', 'certificates', 'social_links', 'directus_files']) {
      final existing = await _req(
          'GET', '/permissions?filter[policy][_eq]=$policyId&filter[collection][_eq]=$c&filter[action][_eq]=read') as List;
      if (existing.isEmpty) {
        await _req('POST', '/permissions', {'policy': policyId, 'collection': c, 'action': 'read', 'fields': ['*']});
        print('public read: $c');
      }
    }
  }

  // ---- content ---------------------------------------------------------------
  final c = fallbackContent;
  final p = c.profile;
  await _req('PATCH', '/items/profile', {
    'name': p.name, 'title': p.title, 'tagline': p.tagline, 'bio': p.bio, 'location': p.location,
    'email': p.email, 'phone': p.phone, 'cv_url': p.cvUrl,
    'languages': [for (final l in p.languages) {'name': l.name, 'level': l.level, 'proficiency': l.proficiency}],
  });
  print('profile: saved');

  await _seed('experiences', [
    for (final e in c.experiences)
      {'year': e.year, 'title': e.title, 'organization': e.organization, 'description': e.description},
  ]);
  await _seed('skills', [for (final s in c.skills) {'name': s.name, 'level': s.level, 'category': s.category}]);
  await _seed('projects', [
    for (final x in c.projects)
      {
        'title': x.title, 'description': x.description, 'technologies': x.technologies, 'emoji': x.emoji,
        'github_url': x.githubUrl, 'demo_url': x.demoUrl,
      },
  ]);
  await _seed('certificates', [
    for (final x in c.certificates)
      {'title': x.title, 'issued_by': x.issuedBy, 'date': x.date, 'image_path': x.imageUrl},
  ]);
  await _seed('social_links', [for (final l in c.socialLinks) {'label': l.label, 'url': l.url}]);

  print('\nDone. Open $base/admin to edit content.');
}

Future<void> _collection(String name, {required List<Map<String, dynamic>> fields, bool singleton = false}) async {
  final res = await http.get(Uri.parse('$base/collections/$name'), headers: _headers());
  if (res.statusCode == 200) {
    print('collection $name: exists, skipped');
    return;
  }
  await _req('POST', '/collections', {
    'collection': name,
    'meta': {'singleton': singleton, if (!singleton) 'sort_field': 'sort'},
    'schema': <String, dynamic>{},
    'fields': [
      {
        'field': 'id',
        'type': 'integer',
        'meta': {'hidden': true, 'readonly': true, 'interface': 'input'},
        'schema': {'is_primary_key': true, 'has_auto_increment': true},
      },
      ...fields,
    ],
  });
  print('collection $name: created');
}

Future<void> _seed(String collection, List<Map<String, dynamic>> items) async {
  final existing = await _req('GET', '/items/$collection?limit=1') as List;
  if (existing.isNotEmpty) {
    print('$collection: already has items, skipped');
    return;
  }
  for (var i = 0; i < items.length; i++) {
    items[i]['sort'] = i + 1;
  }
  await _req('POST', '/items/$collection', items);
  print('$collection: inserted ${items.length}');
}

Map<String, String> _headers() => {
      'Content-Type': 'application/json',
      if (token.isNotEmpty) 'Authorization': 'Bearer $token',
    };

Future<Object?> _req(String method, String path, [Object? body]) async {
  final req = http.Request(method, Uri.parse('$base$path'))..headers.addAll(_headers());
  if (body != null) req.body = jsonEncode(body);
  final res = await http.Response.fromStream(await req.send());
  if (res.statusCode >= 300) {
    throw HttpException('$method $path → ${res.statusCode}: ${res.body}');
  }
  if (res.body.isEmpty) return null;
  return (jsonDecode(res.body) as Map)['data'];
}
