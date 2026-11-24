import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;

import '../data/fallback_content.dart';
import '../data/models.dart';

/// Reads portfolio content from Directus's REST API.
///
/// Configure with environment variables:
///   DIRECTUS_URL    e.g. http://localhost:8055   (unset → fallback content only)
///   DIRECTUS_TOKEN  optional static token; leave unset if the collections are publicly readable
///   CONTENT_CACHE_SECONDS  how long to reuse fetched content (default 60)
class DirectusClient {
  DirectusClient({String? baseUrl, String? token, Duration? cacheFor})
      : baseUrl = _trimSlash(baseUrl ?? Platform.environment['DIRECTUS_URL']),
        token = token ?? Platform.environment['DIRECTUS_TOKEN'],
        cacheFor = cacheFor ??
            Duration(seconds: int.tryParse(Platform.environment['CONTENT_CACHE_SECONDS'] ?? '') ?? 60);

  static final instance = DirectusClient();

  final String? baseUrl;
  final String? token;
  final Duration cacheFor;

  SiteContent? _cached;
  DateTime _cachedAt = DateTime.fromMillisecondsSinceEpoch(0);

  bool get isConfigured => baseUrl != null && baseUrl!.isNotEmpty;

  String assetUrl(String? fileId) => fileId == null ? '' : '$baseUrl/assets/$fileId';

  /// Returns the site content, cached for [cacheFor]. Never throws: on any error
  /// it logs and returns the last good content or the built-in fallback.
  Future<SiteContent> loadContent() async {
    if (!isConfigured) return fallbackContent;
    if (_cached != null && DateTime.now().difference(_cachedAt) < cacheFor) return _cached!;

    try {
      final results = await Future.wait([
        _get('/items/profile'),
        _get('/items/experiences?sort=sort'),
        _get('/items/skills?sort=sort'),
        _get('/items/projects?sort=sort'),
        _get('/items/certificates?sort=sort'),
        _get('/items/social_links?sort=sort'),
      ]);

      List<Map<String, dynamic>> list(Object? data) =>
          (data as List? ?? const []).map((e) => Map<String, dynamic>.from(e as Map)).toList();

      final profileJson = results[0];
      final fb = fallbackContent;

      final content = SiteContent(
        profile: profileJson is Map
            ? Profile.fromJson(Map<String, dynamic>.from(profileJson), assetUrl, fb.profile)
            : fb.profile,
        experiences: _orFallback(list(results[1]).map(Experience.fromJson).toList(), fb.experiences),
        skills: _orFallback(list(results[2]).map(Skill.fromJson).toList(), fb.skills),
        projects: _orFallback(list(results[3]).map(Project.fromJson).toList(), fb.projects),
        certificates: _orFallback(
            list(results[4]).map((j) => Certificate.fromJson(j, assetUrl)).toList(), fb.certificates),
        socialLinks: _orFallback(list(results[5]).map(SocialLink.fromJson).toList(), fb.socialLinks),
      );

      _cached = content;
      _cachedAt = DateTime.now();
      return content;
    } catch (e) {
      stderr.writeln('[directus] failed to load content, using ${_cached != null ? 'cached' : 'fallback'}: $e');
      return _cached ?? fallbackContent;
    }
  }

  Future<Object?> _get(String path) async {
    final res = await http.get(
      Uri.parse('$baseUrl$path'),
      headers: {if (token != null && token!.isNotEmpty) 'Authorization': 'Bearer $token'},
    ).timeout(const Duration(seconds: 5));
    if (res.statusCode != 200) {
      throw HttpException('GET $path → ${res.statusCode}: ${res.body}');
    }
    return (jsonDecode(res.body) as Map)['data'];
  }

  static List<T> _orFallback<T>(List<T> items, List<T> fallback) => items.isEmpty ? fallback : items;

  static String? _trimSlash(String? s) =>
      s == null ? null : (s.endsWith('/') ? s.substring(0, s.length - 1) : s);
}
