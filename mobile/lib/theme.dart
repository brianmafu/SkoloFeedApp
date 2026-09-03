import 'package:flutter/material.dart';

const skoloBlue = Color(0xFF0789EC);
const skoloNavy = Color(0xFF063D78);
const skoloYellow = Color(0xFFFFC928);
const skoloInk = Color(0xFF152033);
const skoloMist = Color(0xFFF3F7FB);

ThemeData buildSkoloTheme() {
  final scheme = ColorScheme.fromSeed(
    seedColor: skoloBlue,
    primary: skoloBlue,
    secondary: skoloYellow,
    surface: Colors.white,
  );
  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    scaffoldBackgroundColor: skoloMist,
    fontFamily: 'sans-serif',
    textTheme: const TextTheme(
      displaySmall: TextStyle(fontWeight: FontWeight.w900, color: skoloInk, height: 1.05),
      headlineSmall: TextStyle(fontWeight: FontWeight.w800, color: skoloInk),
      titleLarge: TextStyle(fontWeight: FontWeight.w800, color: skoloInk),
      bodyLarge: TextStyle(color: Color(0xFF4E5C70), height: 1.45),
    ),
    cardTheme: CardThemeData(
      color: Colors.white,
      elevation: 0,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
    ),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: Colors.white,
      border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
    ),
  );
}

