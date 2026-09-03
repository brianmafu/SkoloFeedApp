import 'package:flutter/material.dart';
import '../theme.dart';

class SkoloLogo extends StatelessWidget {
  const SkoloLogo({super.key, this.compact = false, this.light = false});
  final bool compact;
  final bool light;

  @override
  Widget build(BuildContext context) {
    final color = light ? Colors.white : skoloBlue;
    return Row(mainAxisSize: MainAxisSize.min, children: [
      Container(
        width: compact ? 42 : 54,
        height: compact ? 42 : 54,
        decoration: BoxDecoration(color: light ? Colors.white24 : skoloBlue.withValues(alpha: .12), shape: BoxShape.circle),
        child: Icon(Icons.notifications_active_rounded, color: color, size: compact ? 25 : 32),
      ),
      const SizedBox(width: 10),
      Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
        Text('SkoloFeed', style: TextStyle(fontSize: compact ? 23 : 31, fontWeight: FontWeight.w900, color: color, letterSpacing: -1)),
        if (!compact) Text('Your School, On Your Phone', style: TextStyle(color: light ? skoloYellow : skoloNavy, fontSize: 11, fontWeight: FontWeight.w700)),
      ]),
    ]);
  }
}

