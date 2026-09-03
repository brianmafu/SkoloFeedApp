import 'package:flutter/material.dart';
import '../models/post.dart';
import '../services/api_service.dart';
import '../services/session.dart';
import '../theme.dart';
import '../widgets/skolo_logo.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});
  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int tab = 0;
  late Future<List<FeedPost>> posts;
  final categories = const [('All', '✨'), ('Learning', '🎓'), ('Sport', '⚽'), ('Awards', '🏆'), ('Events', '📅')];
  int selectedCategory = 0;
  final ApiService _apiService = ApiService();

  @override
  void initState() { super.initState(); posts = _loadPosts(); }

  Future<List<FeedPost>> _loadPosts() async => _apiService.getFeed();

  Future<void> _toggleLike(FeedPost item) async {
    final currentPosts = await posts;
    final currentIndex = currentPosts.indexWhere((post) => post.id == item.id);
    if (currentIndex == -1) return;

    final target = currentPosts[currentIndex];
    final nextLiked = !target.isLiked;
    final optimistic = target.copyWith(
      likes: (nextLiked ? target.likes + 1 : target.likes - 1).clamp(0, 2147483647),
      isLiked: nextLiked,
    );

    final updated = [...currentPosts];
    updated[currentIndex] = optimistic;
    setState(() => posts = Future.value(updated));

    final result = await _apiService.toggleLike(item.id, liked: target.isLiked);
    if (result != null) {
      final synced = [...updated];
      final syncIndex = synced.indexWhere((post) => post.id == item.id);
      if (syncIndex != -1) {
        synced[syncIndex] = synced[syncIndex].copyWith(likes: result.likes, isLiked: result.isLiked);
      }
      setState(() => posts = Future.value(synced));
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        toolbarHeight: 72,
        backgroundColor: Colors.white,
        title: const SkoloLogo(compact: true),
        actions: [
          IconButton(onPressed: () {}, icon: const Badge(child: Icon(Icons.notifications_none_rounded))),
          Padding(
            padding: const EdgeInsets.only(right: 12),
            child: GestureDetector(
              onTap: () async {
                await Session.clear();
                if (!mounted) return;
                Navigator.pushReplacementNamed(context, '/login');
              },
              child: CircleAvatar(
                backgroundColor: skoloYellow,
                child: Text(
                  (Session.currentParent != null ? ((Session.currentParent!['first_name'] ?? '') as String).split(' ').map((s) => s.isNotEmpty ? s[0] : '').take(2).join() : 'NM'),
                  style: const TextStyle(fontWeight: FontWeight.w800, color: skoloNavy),
                ),
              ),
            ),
          )
        ],
      ),
      body: tab == 0 ? _feed() : _placeholder(),
      bottomNavigationBar: NavigationBar(
        selectedIndex: tab, onDestinationSelected: (value) => setState(() => tab = value),
        destinations: const [NavigationDestination(icon: Icon(Icons.home_outlined), selectedIcon: Icon(Icons.home_rounded), label: 'Feed'), NavigationDestination(icon: Icon(Icons.explore_outlined), label: 'Discover'), NavigationDestination(icon: Icon(Icons.bookmark_outline), label: 'Saved'), NavigationDestination(icon: Icon(Icons.person_outline), label: 'Profile')],
      ),
    );
  }

  Widget _feed() => RefreshIndicator(
    onRefresh: () async => setState(() => posts = _loadPosts()),
    child: CustomScrollView(slivers: [
      SliverToBoxAdapter(child: Container(
        margin: const EdgeInsets.fromLTRB(16, 16, 16, 8), padding: const EdgeInsets.all(22),
        decoration: BoxDecoration(gradient: const LinearGradient(colors: [skoloNavy, skoloBlue]), borderRadius: BorderRadius.circular(28)),
        child: const Row(children: [Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text('Good afternoon, Naledi 👋', style: TextStyle(color: Colors.white, fontWeight: FontWeight.w900, fontSize: 22)), SizedBox(height: 7), Text('Here’s what’s happening at Lakeview Primary.', style: TextStyle(color: Colors.white70, height: 1.35))])), Text('🏫', style: TextStyle(fontSize: 48))]),
      )),
      SliverToBoxAdapter(child: SizedBox(height: 62, child: ListView.builder(scrollDirection: Axis.horizontal, padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8), itemCount: categories.length, itemBuilder: (_, i) => Padding(padding: const EdgeInsets.symmetric(horizontal: 4), child: ChoiceChip(selected: i == selectedCategory, onSelected: (_) => setState(() => selectedCategory = i), label: Text('${categories[i].$2} ${categories[i].$1}')))))),
      FutureBuilder<List<FeedPost>>(future: posts, builder: (_, snapshot) {
        if (!snapshot.hasData) return const SliverFillRemaining(child: Center(child: CircularProgressIndicator()));
        final items = snapshot.data!;
        return SliverList.builder(itemCount: items.length, itemBuilder: (_, index) => _postCard(items[index]));
      }),
      const SliverToBoxAdapter(child: SizedBox(height: 24)),
    ]),
  );

  Widget _postCard(FeedPost post) => Card(
    margin: const EdgeInsets.fromLTRB(16, 8, 16, 8), clipBehavior: Clip.antiAlias,
    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Container(
        height: 210, width: double.infinity,
        decoration: BoxDecoration(gradient: LinearGradient(begin: Alignment.topLeft, end: Alignment.bottomRight, colors: [Color(post.color), Color(post.color).withValues(alpha: .65)])),
        child: Stack(children: [Center(child: Text(post.emoji, style: const TextStyle(fontSize: 92))), Positioned(top: 14, left: 14, child: Chip(backgroundColor: post.isUrgent ? skoloYellow : Colors.white, side: BorderSide.none, avatar: Icon(post.isUrgent ? Icons.priority_high : Icons.verified_rounded, size: 17, color: skoloBlue), label: Text(post.isUrgent ? 'IMPORTANT' : 'APPROVED', style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w900))))]),
      ),
      Padding(padding: const EdgeInsets.all(18), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [Expanded(child: Text(post.school, style: const TextStyle(color: skoloBlue, fontWeight: FontWeight.w800))), Text(post.category, style: const TextStyle(color: Colors.black45, fontSize: 12))]),
        const SizedBox(height: 8), Text(post.title, style: Theme.of(context).textTheme.titleLarge), const SizedBox(height: 8), Text(post.caption, style: Theme.of(context).textTheme.bodyLarge),
        const Divider(height: 28), Row(children: [
          InkWell(
            borderRadius: BorderRadius.circular(18),
            onTap: () => _toggleLike(post),
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 4),
              child: Row(
                children: [
                  Icon(post.isLiked ? Icons.favorite_rounded : Icons.favorite_border_rounded, size: 21, color: post.isLiked ? Colors.red : Colors.black87),
                  const SizedBox(width: 6),
                  Text('${post.likes}'),
                ],
              ),
            ),
          ),
          const SizedBox(width: 20),
          const Icon(Icons.chat_bubble_outline_rounded, size: 20),
          const SizedBox(width: 6),
          Text('${post.comments}'),
          const Spacer(),
          const Icon(Icons.share_outlined),
          const SizedBox(width: 20),
          const Icon(Icons.bookmark_border_rounded),
        ]),
      ])),
    ]),
  );

  Widget _placeholder() => const Center(child: Column(mainAxisSize: MainAxisSize.min, children: [Text('🚧', style: TextStyle(fontSize: 56)), SizedBox(height: 12), Text('This space is coming soon', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 20))]));
}

