export type Stats = {schools: number; active_schools: number; posts: number; pending_posts: number; published_posts: number; total_reactions: number};
export type School = {id: string; name: string; city: string; province: string; emis_number: string; learner_count: number; status: 'pending'|'active'|'suspended'; created_at: string};
export type Post = {id: string; title: string; body: string; category: string; school_name: string; status: 'draft'|'pending'|'published'|'rejected'; emoji: string; likes: number; comments: number; is_urgent: boolean; created_at: string};

