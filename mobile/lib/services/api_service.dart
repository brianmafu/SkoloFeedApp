import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/post.dart';
import 'session.dart';

class ApiService {
  ApiService({this.baseUrl = const String.fromEnvironment('API_BASE_URL', defaultValue: 'http://localhost:8000/api/v1')});
  final String baseUrl;

  Future<List<FeedPost>> getFeed() async {
    try {
      // If a session has a selected school, ask for school-specific posts
      final schoolId = Session.currentSchoolId;
      final query = schoolId != null ? '?status=published&school_id=$schoolId' : '?status=published';
      final response = await http.get(Uri.parse('$baseUrl/posts$query')).timeout(const Duration(seconds: 6));
      if (response.statusCode != 200) return const [];
      final body = jsonDecode(response.body) as Map<String, dynamic>;
      final items = body['items'] as List<dynamic>? ?? const [];
      return items.map((item) => FeedPost.fromJson(item as Map<String, dynamic>)).toList();
    } catch (_) {
      return const [];
    }
  }

  Future<List<Map<String, dynamic>>> getSchools() async {
    try {
      final response = await http.get(Uri.parse('$baseUrl/schools')).timeout(const Duration(seconds: 6));
      if (response.statusCode != 200) return const [];
      final body = jsonDecode(response.body) as Map<String, dynamic>;
      final items = body['items'] as List<dynamic>? ?? const [];
      return items.map((item) => Map<String, dynamic>.from(item as Map)).toList();
    } catch (_) {
      return const [];
    }
  }

  Future<Map<String, dynamic>?> registerParent(Map<String, dynamic> payload) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/parents'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode(payload),
      ).timeout(const Duration(seconds: 8));
      if (response.statusCode != 201) return null;
      return jsonDecode(response.body) as Map<String, dynamic>;
    } catch (_) {
      return null;
    }
  }

  Future<FeedPost?> toggleLike(String postId, {required bool liked}) async {
    try {
      final url = Uri.parse('$baseUrl/posts/$postId/like');
      final response = liked
          ? await http.delete(url).timeout(const Duration(seconds: 4))
          : await http.post(url).timeout(const Duration(seconds: 4));

      if (response.statusCode != 200) return null;
      final body = jsonDecode(response.body) as Map<String, dynamic>;
      return FeedPost(
        id: postId,
        title: '',
        caption: '',
        category: 'School news',
        school: 'Your school',
        emoji: '📣',
        color: 0xFF0789EC,
        likes: body['likes'] ?? 0,
        comments: 0,
        isLiked: body['liked'] ?? false,
      );
    } catch (_) {
      return null;
    }
  }

  Future<Map<String, dynamic>?> loginParent(String email, String password) async {
    try {
      final response = await http.post(Uri.parse('$baseUrl/auth/login'), headers: {'Content-Type': 'application/json'}, body: jsonEncode({'email': email, 'password': password})).timeout(const Duration(seconds: 6));
      if (response.statusCode != 200) return null;
      return jsonDecode(response.body) as Map<String, dynamic>;
    } catch (_) {
      return null;
    }
  }
}

