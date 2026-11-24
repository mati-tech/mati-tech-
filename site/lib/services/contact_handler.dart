import 'dart:io';

import 'package:http/http.dart' as http;
import 'package:shelf/shelf.dart';

/// Handles `POST /api/contact` from the (JS-free) contact form and forwards it
/// to Telegram. The bot token stays on the server — it is read from env vars:
///   TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
/// Redirects back to `/?contact=sent#contact` or `/?contact=error#contact`.
Future<Response> handleContact(Request request) async {
  Response back(String status) => Response.seeOther('/?contact=$status#contact');

  try {
    final body = await request.readAsString();
    if (body.length > 10000) return back('error');
    final f = Uri.splitQueryString(body);

    String field(String k, int max) => _clip((f[k] ?? '').trim(), max);
    final name = field('name', 200);
    final email = field('email', 200);
    final subject = field('subject', 200);
    final message = field('message', 4000);

    final emailOk = RegExp(r'^[^@\s]+@[^@\s]+\.[^@\s]+$').hasMatch(email);
    if (name.isEmpty || !emailOk || subject.isEmpty || message.length < 10) return back('error');

    final token = Platform.environment['TELEGRAM_BOT_TOKEN'];
    final chatId = Platform.environment['TELEGRAM_CHAT_ID'];
    if (token == null || chatId == null) {
      stderr.writeln('[contact] TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set; message dropped');
      return back('error');
    }

    final text = '📩 New Contact Form Submission:\n'
        '👤 Name: $name\n📧 Email: $email\n📝 Subject: $subject\n💬 Message: $message';
    final res = await http
        .post(Uri.parse('https://api.telegram.org/bot$token/sendMessage'), body: {'chat_id': chatId, 'text': text})
        .timeout(const Duration(seconds: 10));
    return back(res.statusCode == 200 ? 'sent' : 'error');
  } catch (e) {
    stderr.writeln('[contact] $e');
    return back('error');
  }
}

String _clip(String s, int max) => s.length <= max ? s : s.substring(0, max);
