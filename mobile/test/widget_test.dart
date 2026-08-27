import 'package:flutter_test/flutter_test.dart';
import 'package:skolofeed_mobile/main.dart';

void main() {
  testWidgets('renders SkoloFeed onboarding', (tester) async {
    await tester.pumpWidget(const SkoloFeedApp());
    expect(find.text('SkoloFeed'), findsOneWidget);
    expect(find.text('Everything school. One clean feed.'), findsOneWidget);
  });
}
