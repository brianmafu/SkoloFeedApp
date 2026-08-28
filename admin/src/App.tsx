import {useEffect, useMemo, useState} from 'react';
import {Bell, Check, ChevronRight, FileCheck2, GraduationCap, Heart, LayoutDashboard, Menu, MoreHorizontal, School as SchoolIcon, Search, Settings, ShieldCheck, Users, X} from 'lucide-react';
import {api} from './api';
import type {Post, School, Stats} from './types';

const initialStats: Stats = {schools: 0, active_schools: 0, posts: 0, pending_posts: 0, published_posts: 0, total_reactions: 0};

const emptySchoolForm = {
  name: '',
  province: 'Gauteng',
  city: '',
  emis_number: '',
  contact_email: '',
  contact_phone: '',
  principal_name: '',
  learner_count: '300',
};

function App() {
  const [authenticated, setAuthenticated] = useState(Boolean(sessionStorage.getItem('skolofeed_admin_token')));
  const [email, setEmail] = useState('admin@lakeview.school');
  const [password, setPassword] = useState('admin123');
  const [view, setView] = useState('Overview');
  const [stats, setStats] = useState(initialStats);
  const [posts, setPosts] = useState<Post[]>([]);
  const [schools, setSchools] = useState<School[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');
  const [schoolForm, setSchoolForm] = useState(emptySchoolForm);

  const nav = useMemo(() => [
    {name: 'Overview', icon: LayoutDashboard},
    {name: 'Schools', icon: SchoolIcon},
    {name: 'Moderation', icon: ShieldCheck, badge: stats.pending_posts},
    {name: 'Community', icon: Users},
    {name: 'Settings', icon: Settings},
  ], [stats.pending_posts]);

  const loadDashboard = async () => {
    try {
      setLoading(true);
      setError('');
      const [dashboardStats, postList, schoolList] = await Promise.all([
        api.stats(),
        api.posts(),
        api.schools(),
      ]);
      setStats(dashboardStats);
      setPosts(postList.items || []);
      setSchools(schoolList.items || []);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not load live data from the backend.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (authenticated) {
      loadDashboard();
    }
  }, [authenticated]);

  const login = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (!email || !password) {
      setError('Enter both email and password.');
      return;
    }
    try {
      setLoading(true);
      // Call auth gateway to validate admin (development allows no token)
      const res = await fetch('http://localhost:4000/auth/admin-check');
      if (!res.ok) throw new Error('Authentication failed');
      sessionStorage.setItem('skolofeed_admin_token', 'development-admin-token');
      setAuthenticated(true);
      setError('');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Login failed');
    } finally {
      setLoading(false);
    }
  };

  const moderate = async (post: Post, status: 'published' | 'rejected') => {
    try {
      await api.moderate(post.id, status);
      setPosts((current) => current.filter((item) => item.id !== post.id));
      await loadDashboard();
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Could not moderate this post.');
    }
  };

  const createSchool = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    try {
      const payload = {
        ...schoolForm,
        learner_count: Number(schoolForm.learner_count || 0),
        terms_accepted: true,
      };
      await api.createSchool(payload);
      setSchoolForm(emptySchoolForm);
      setNotice('School created successfully.');
      await loadDashboard();
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'School creation failed.');
    }
  };

  if (!authenticated) {
    return (
      <div className="auth-shell">
        <div className="auth-card">
          <div className="auth-brand">
            <span className="logoMark">🔔</span>
            <div>
              <strong>SkoloFeed</strong>
              <small>School administration</small>
            </div>
          </div>
          <h1>Sign in</h1>
          <p>Access the live school dashboard and moderation queue.</p>
          <form onSubmit={login}>
            <label>
              <span>Email</span>
              <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} />
            </label>
            <label>
              <span>Password</span>
              <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
            </label>
            {error && <div className="form-error">{error}</div>}
            <button type="submit" className="primary full">Log in</button>
          </form>
        </div>
      </div>
    );
  }

  return (
    <div className="shell">
      <aside>
        <div className="logo"><span className="logoMark">🔔</span><span>SkoloFeed<small>ADMIN</small></span></div>
        <nav>{nav.map((item) => <button key={item.name} className={view === item.name ? 'active' : ''} onClick={() => setView(item.name)}><item.icon size={20}/><span>{item.name}</span>{item.badge ? <b>{item.badge}</b> : null}</button>)}</nav>
        <div className="safety"><ShieldCheck/><strong>Safe by design</strong><small>Every post is moderated before families see it.</small></div>
        <div className="profile"><div className="avatar">NM</div><span><strong>N. Mokoena</strong><small>Super administrator</small></span><MoreHorizontal size={18}/></div>
      </aside>
      <main>
        <header>
          <button className="mobileMenu"><Menu /></button>
          <div><h1>{view}</h1><p>{new Date().toLocaleDateString('en-ZA', {weekday: 'long', day: 'numeric', month: 'long'})}</p></div>
          <div className="headerActions">
            <label><Search size={19}/><input placeholder="Search anything…" /></label>
            <button className="iconButton"><Bell size={20}/><i /></button>
            <button className="primary" onClick={() => setNotice('Live sync enabled.')}>+ New announcement</button>
          </div>
        </header>

        {notice && <div className="notice">{notice}<button onClick={() => setNotice('')}>×</button></div>}
        {error && <div className="notice error">{error}</div>}

        <section className="content">
          <div className="welcome">
            <div>
              <span className="eyebrow">SKOLOFEED CONTROL CENTRE</span>
              <h2>Schools are talking.<br/>Keep it safe and useful.</h2>
              <p>Review live school content, approve updates, and keep communities informed.</p>
              <button>View pending posts <ChevronRight size={17}/></button>
            </div>
            <div className="welcomeArt"><span>📚</span><span>🏆</span><span>⚽</span><div><ShieldCheck size={46}/><strong>{stats.published_posts.toLocaleString()}</strong><small>approved updates</small></div></div>
          </div>

          <div className="metrics">
            <Metric icon={<SchoolIcon />} color="blue" label="Schools onboarded" value={stats.schools} detail={`${stats.active_schools} active`} />
            <Metric icon={<FileCheck2 />} color="yellow" label="Awaiting review" value={stats.pending_posts} detail="Needs your attention" />
            <Metric icon={<GraduationCap />} color="purple" label="Posts published" value={stats.published_posts} detail="Across all schools" />
            <Metric icon={<Heart />} color="coral" label="Family interactions" value={stats.total_reactions.toLocaleString()} detail="Likes and comments" />
          </div>

          <div className="grid">
            <article className="panel moderation">
              <div className="panelTitle">
                <div><h3>Waiting for approval</h3><p>Content submitted by school administrators</p></div>
                <button>View all</button>
              </div>
              <div className="postList">
                {loading ? <div className="empty-state">Loading live content…</div> : posts.filter((post) => post.status === 'pending').length === 0 ? <div className="empty-state">No pending posts right now.</div> : posts.filter((post) => post.status === 'pending').slice(0, 4).map((post) => (
                  <div className="post" key={post.id}>
                    <div className="postEmoji">{post.emoji || '📣'}</div>
                    <div className="postCopy">
                      <span>{post.school_name} · {post.category}</span>
                      <strong>{post.title}</strong>
                      <p>{post.body}</p>
                    </div>
                    {post.is_urgent && <em>IMPORTANT</em>}
                    <div className="postActions">
                      <button className="reject" title="Reject" onClick={() => moderate(post, 'rejected')}><X /></button>
                      <button className="approve" title="Approve" onClick={() => moderate(post, 'published')}><Check /></button>
                    </div>
                  </div>
                ))}
              </div>
            </article>

            <article className="panel schools">
              <div className="panelTitle">
                <div><h3>School onboarding</h3><p>New school registrations</p></div>
                <button>Manage</button>
              </div>
              <form className="school-form" onSubmit={createSchool}>
                <input placeholder="School name" value={schoolForm.name} onChange={(e) => setSchoolForm((current) => ({...current, name: e.target.value}))} />
                <input placeholder="City" value={schoolForm.city} onChange={(e) => setSchoolForm((current) => ({...current, city: e.target.value}))} />
                <input placeholder="Province" value={schoolForm.province} onChange={(e) => setSchoolForm((current) => ({...current, province: e.target.value}))} />
                <input placeholder="EMIS number" value={schoolForm.emis_number} onChange={(e) => setSchoolForm((current) => ({...current, emis_number: e.target.value}))} />
                <input placeholder="Principal name" value={schoolForm.principal_name} onChange={(e) => setSchoolForm((current) => ({...current, principal_name: e.target.value}))} />
                <input placeholder="Contact email" type="email" value={schoolForm.contact_email} onChange={(e) => setSchoolForm((current) => ({...current, contact_email: e.target.value}))} />
                <input placeholder="Contact phone" value={schoolForm.contact_phone} onChange={(e) => setSchoolForm((current) => ({...current, contact_phone: e.target.value}))} />
                <input placeholder="Learner count" type="number" value={schoolForm.learner_count} onChange={(e) => setSchoolForm((current) => ({...current, learner_count: e.target.value}))} />
                <button type="submit" className="primary full">Create school</button>
              </form>
              {schools.length === 0 ? <div className="empty-state small">No live schools yet.</div> : schools.slice(0, 4).map((school) => (
                <div className="schoolRow" key={school.id}>
                  <div className="schoolBadge">{school.name.slice(0, 2).toUpperCase()}</div>
                  <div><strong>{school.name}</strong><span>{school.city}, {school.province} · {school.learner_count} learners</span></div>
                  <span className={`status ${school.status}`}>{school.status}</span>
                </div>
              ))}
            </article>
          </div>
        </section>
      </main>
    </div>
  );
}

function Metric({icon, color, label, value, detail}: {icon: React.ReactNode; color: string; label: string; value: string | number; detail: string}) {
  return <article className="metric"><div className={`metricIcon ${color}`}>{icon}</div><div><span>{label}</span><strong>{value}</strong><small>{detail}</small></div></article>;
}

export default App;

