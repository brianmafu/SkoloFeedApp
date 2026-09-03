import 'package:flutter/material.dart';
import 'dart:async';
import 'package:flutter/material.dart';
import 'screens/home_screen.dart';
import 'screens/login_screen.dart';
import 'screens/onboarding_screen.dart';
import 'screens/register_screen.dart';
import 'theme.dart';
import 'services/session.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Session.restore();
  runApp(SkoloFeedApp(initialRoute: Session.currentParent != null ? '/home' : '/onboarding'));
}

class SkoloFeedApp extends StatelessWidget {
  final String initialRoute;
  const SkoloFeedApp({super.key, required this.initialRoute});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'SkoloFeed',
      debugShowCheckedModeBanner: false,
      theme: buildSkoloTheme(),
      initialRoute: initialRoute,
      routes: {
        '/onboarding': (_) => const OnboardingScreen(),
        '/login': (_) => const LoginScreen(),
        '/register': (_) => const RegisterScreen(),
        '/home': (_) => const HomeScreen(),
      },
    );
  }
}

