class FeedPost {
  const FeedPost({
    required this.id,
    required this.title,
    required this.caption,
    required this.category,
    required this.school,
    required this.emoji,
    required this.color,
    required this.likes,
    required this.comments,
    this.isUrgent = false,
    this.isLiked = false,
  });

  final String id;
  final String title;
  final String caption;
  final String category;
  final String school;
  final String emoji;
  final int color;
  final int likes;
  final int comments;
  final bool isUrgent;
  final bool isLiked;

  static int _parseColour(Object? value) {
    final raw = value?.toString() ?? '';
    return int.tryParse(raw.replaceFirst('0x', ''), radix: 16) ?? 0xFF0789EC;
  }

  FeedPost copyWith({bool? isLiked, int? likes}) => FeedPost(
        id: id,
        title: title,
        caption: caption,
        category: category,
        school: school,
        emoji: emoji,
        color: color,
        likes: likes ?? this.likes,
        comments: comments,
        isUrgent: isUrgent,
        isLiked: isLiked ?? this.isLiked,
      );

  factory FeedPost.fromJson(Map<String, dynamic> json) => FeedPost(
        id: json['id'].toString(),
        title: json['title'] ?? '',
        caption: json['body'] ?? '',
        category: json['category'] ?? 'School news',
        school: json['school_name'] ?? 'Your school',
        emoji: json['emoji'] ?? '📣',
        color: _parseColour(json['colour']),
        likes: json['likes'] ?? 0,
        comments: json['comments'] ?? 0,
        isUrgent: json['is_urgent'] ?? false,
        isLiked: false,
      );
}

const demoPosts = [
  FeedPost(id: '1', title: 'Grade 5 Science Fair 🧪', caption: 'Amazing volcano experiments! Well done to every young scientist.', category: 'Educational', school: 'Lakeview Primary', emoji: '🔬', color: 0xFF087FDD, likes: 124, comments: 12),
  FeedPost(id: '2', title: 'Soccer team win! ⚽', caption: 'U11s take the win. Next fixture is Friday at 14:30 on the main field.', category: 'Sport', school: 'Lakeview Primary', emoji: '🏆', color: 0xFF7654D8, likes: 89, comments: 8),
  FeedPost(id: '3', title: 'Parent meeting reminder', caption: 'Join us in the school hall on Thursday at 17:30. Please arrive 10 minutes early.', category: 'Parent meetings', school: 'Lakeview Primary', emoji: '👨‍👩‍👧', color: 0xFFF39B24, likes: 32, comments: 4, isUrgent: true),
];
