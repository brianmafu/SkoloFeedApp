import 'dart:convert';
import 'package:shared_preferences/shared_preferences.dart';

class Session {
  static Map<String, dynamic>? currentParent;

  static String? get currentSchoolId => currentParent == null ? null : (currentParent!['school_id']?.toString());

  static void setParent(Map<String, dynamic> parent) {
    currentParent = parent;
  }

  static Future<void> save() async {
    final prefs = await SharedPreferences.getInstance();
    if (currentParent == null) {
      await prefs.remove('skolofeed_parent');
      return;
    }
    await prefs.setString('skolofeed_parent', jsonEncode(currentParent));
  }

  static Future<bool> restore() async {
    final prefs = await SharedPreferences.getInstance();
    final s = prefs.getString('skolofeed_parent');
    if (s == null) return false;
    try {
      currentParent = Map<String, dynamic>.from(jsonDecode(s) as Map);
      return true;
    } catch (_) {
      return false;
    }
  }

  static Future<void> clear() async {
    currentParent = null;
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('skolofeed_parent');
  }
}
