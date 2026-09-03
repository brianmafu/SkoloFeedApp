import 'package:flutter/material.dart';
import '../theme.dart';

class OnboardingScreen extends StatefulWidget {
  const OnboardingScreen({super.key});
  @override
  State<OnboardingScreen> createState() => _OnboardingScreenState();
}

class _OnboardingScreenState extends State<OnboardingScreen> {
  final controller = PageController();
  int page = 0;
  static const pages = [
    ('Everything school. One clean feed.', 'No more important notices buried in busy chat groups. Catch up in seconds.', Icons.auto_awesome_rounded, skoloBlue),
    ('Safe by design.', 'Only approved school content reaches families. Learners get an age-appropriate experience.', Icons.verified_user_rounded, Color(0xFF6751D7)),
    ('Never miss the important stuff.', 'Choose your interests and get instant school-approved notifications.', Icons.notifications_active_rounded, Color(0xFFF2A51D)),
  ];

  void next() {
    if (page == pages.length - 1) {
      Navigator.pushReplacementNamed(context, '/register');
    } else {
      controller.nextPage(duration: const Duration(milliseconds: 350), curve: Curves.easeOutCubic);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(child: Padding(
        padding: const EdgeInsets.fromLTRB(24, 18, 24, 20),
        child: Column(children: [
          const Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
            Text('SkoloFeed', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 24, color: skoloNavy)),
            Chip(label: Text('🇿🇦 SA schools')),
          ]),
          Expanded(child: PageView.builder(
            controller: controller,
            onPageChanged: (value) => setState(() => page = value),
            itemCount: pages.length,
            itemBuilder: (_, index) {
              final item = pages[index];
              return Column(mainAxisAlignment: MainAxisAlignment.center, children: [
                Container(
                  width: 250, height: 250,
                  decoration: BoxDecoration(color: item.$4, borderRadius: BorderRadius.circular(64), boxShadow: [BoxShadow(color: item.$4.withValues(alpha: .25), blurRadius: 35, offset: const Offset(0, 18))]),
                  child: Stack(alignment: Alignment.center, children: [
                    Positioned(top: 25, right: 28, child: Text(index == 0 ? '✨' : index == 1 ? '🛡️' : '🔔', style: const TextStyle(fontSize: 38))),
                    Icon(item.$3, size: 105, color: Colors.white),
                    Positioned(bottom: 27, child: Container(padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 9), decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(30)), child: Text(index == 0 ? 'Clean • Easy • Engaging' : index == 1 ? 'Private • Safe • Approved' : 'Relevant • Instant • Simple', style: const TextStyle(fontWeight: FontWeight.w800, color: skoloNavy)))),
                  ]),
                ),
                const SizedBox(height: 46),
                Text(item.$1, textAlign: TextAlign.center, style: Theme.of(context).textTheme.displaySmall),
                const SizedBox(height: 16),
                Text(item.$2, textAlign: TextAlign.center, style: Theme.of(context).textTheme.bodyLarge),
              ]);
            },
          )),
          Row(mainAxisAlignment: MainAxisAlignment.center, children: List.generate(pages.length, (i) => AnimatedContainer(duration: const Duration(milliseconds: 250), margin: const EdgeInsets.all(4), width: i == page ? 26 : 8, height: 8, decoration: BoxDecoration(color: i == page ? skoloBlue : const Color(0xFFD7E1EC), borderRadius: BorderRadius.circular(8))))),
          const SizedBox(height: 20),
          FilledButton(onPressed: next, style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(58), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(18)), textStyle: const TextStyle(fontSize: 17, fontWeight: FontWeight.w800)), child: Text(page == pages.length - 1 ? 'Create account' : 'Continue')),
          const SizedBox(height: 8),
          TextButton(onPressed: () => Navigator.pushReplacementNamed(context, '/login'), child: const Text('I already have an account')),
        ]),
      )),
    );
  }
}

