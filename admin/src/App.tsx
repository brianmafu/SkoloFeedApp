import {useEffect, useState} from 'react';
import {Bell, Check, ChevronRight, FileCheck2, GraduationCap, Heart, LayoutDashboard, Menu, MoreHorizontal, School as SchoolIcon, Search, Settings, ShieldCheck, Users, X} from 'lucide-react';
import {api} from './api';
import type {Post, School, Stats} from './types';

const fallbackStats: Stats = {schools: 48, active_schools: 42, posts: 1284, pending_posts: 7, published_posts: 1249, total_reactions: 18420};
const fallbackPosts: Post[] = [
  {id:'demo-1',title:'Parent meeting reminder',body:'Join us in the school hall on Thursday at 17:30.',category:'Parent meetings',school_name:'Lakeview Primary',status:'pending',emoji:'👨‍👩‍👧',likes:32,comments:4,is_urgent:true,created_at:new Date().toISOString()},
  {id:'demo-2',title:'Grade 5 Science Fair',body:'Amazing volcano experiments from our young scientists.',category:'Educational',school_name:'Mhlabeni Primary',status:'pending',emoji:'🔬',likes:124,comments:12,is_urgent:false,created_at:new Date().toISOString()},
];
const fallbackSchools: School[] = [
  {id:'school-1',name:'Lakeview Primary',city:'Johannesburg',province:'Gauteng',emis_number:'700400100',learner_count:684,status:'active',created_at:new Date().toISOString()},
  {id:'school-2',name:'Mhlabeni Primary',city:'Soweto',province:'Gauteng',emis_number:'700400102',learner_count:512,status:'pending',created_at:new Date().toISOString()},
];

function App() {
  const [view, setView] = useState('Overview');
  const [stats, setStats] = useState(fallbackStats);
  const [posts, setPosts] = useState(fallbackPosts);
  const [schools, setSchools] = useState(fallbackSchools);
  const [notice, setNotice] = useState('');

  useEffect(() => {
    Promise.all([api.stats(), api.posts(), api.schools()]).then(([s,p,sc]) => {setStats(s); setPosts(p.items); setSchools(sc.items)}).catch(() => setNotice('Demo data shown — connect the API to manage live schools.'));
  }, []);

  const moderate = async (post: Post, status: 'published'|'rejected') => {
    if (post.id.startsWith('demo-')) {setPosts(v => v.filter(p => p.id !== post.id)); return;}
    await api.moderate(post.id, status); setPosts(v => v.filter(p => p.id !== post.id));
  };

  const nav = [{name:'Overview',icon:LayoutDashboard},{name:'Schools',icon:SchoolIcon},{name:'Moderation',icon:ShieldCheck,badge:stats.pending_posts},{name:'Community',icon:Users},{name:'Settings',icon:Settings}];
  return <div className="shell">
    <aside>
      <div className="logo"><span className="logoMark">🔔</span><span>SkoloFeed<small>ADMIN</small></span></div>
      <nav>{nav.map(item => <button key={item.name} className={view===item.name?'active':''} onClick={()=>setView(item.name)}><item.icon size={20}/><span>{item.name}</span>{item.badge ? <b>{item.badge}</b>:null}</button>)}</nav>
      <div className="safety"><ShieldCheck/><strong>Safe by design</strong><small>Every post is reviewed before families see it.</small></div>
      <div className="profile"><div className="avatar">NM</div><span><strong>N. Mokoena</strong><small>Super administrator</small></span><MoreHorizontal size={18}/></div>
    </aside>
    <main>
      <header><button className="mobileMenu"><Menu/></button><div><h1>{view}</h1><p>Thursday, 27 August</p></div><div className="headerActions"><label><Search size={19}/><input placeholder="Search anything…"/></label><button className="iconButton"><Bell size={20}/><i/></button><button className="primary">+ New announcement</button></div></header>
      {notice && <div className="notice">{notice}<button onClick={()=>setNotice('')}>×</button></div>}
      <section className="content">
        <div className="welcome"><div><span className="eyebrow">SKOLOFEED CONTROL CENTRE</span><h2>Schools are talking.<br/>Keep it safe and useful.</h2><p>Review school content, welcome new communities, and see what parents engage with.</p><button>View pending posts <ChevronRight size={17}/></button></div><div className="welcomeArt"><span>📚</span><span>🏆</span><span>⚽</span><div><ShieldCheck size={46}/><strong>{stats.published_posts.toLocaleString()}</strong><small>approved updates</small></div></div></div>
        <div className="metrics">
          <Metric icon={<SchoolIcon/>} color="blue" label="Schools onboarded" value={stats.schools} detail={`${stats.active_schools} active`}/>
          <Metric icon={<FileCheck2/>} color="yellow" label="Awaiting review" value={stats.pending_posts} detail="Needs your attention"/>
          <Metric icon={<GraduationCap/>} color="purple" label="Posts published" value={stats.published_posts} detail="Across all schools"/>
          <Metric icon={<Heart/>} color="coral" label="Family interactions" value={stats.total_reactions.toLocaleString()} detail="Likes and comments"/>
        </div>
        <div className="grid">
          <article className="panel moderation"><div className="panelTitle"><div><h3>Waiting for approval</h3><p>Content submitted by school administrators</p></div><button>View all</button></div>
            <div className="postList">{posts.filter(p=>p.status==='pending').slice(0,4).map(post=><div className="post" key={post.id}><div className="postEmoji">{post.emoji}</div><div className="postCopy"><span>{post.school_name} · {post.category}</span><strong>{post.title}</strong><p>{post.body}</p></div>{post.is_urgent&&<em>IMPORTANT</em>}<div className="postActions"><button className="reject" title="Reject" onClick={()=>moderate(post,'rejected')}><X/></button><button className="approve" title="Approve" onClick={()=>moderate(post,'published')}><Check/></button></div></div>)}</div>
          </article>
          <article className="panel schools"><div className="panelTitle"><div><h3>School onboarding</h3><p>Recently registered communities</p></div><button>Manage</button></div>
            {schools.slice(0,4).map(s=><div className="schoolRow" key={s.id}><div className="schoolBadge">{s.name.slice(0,2).toUpperCase()}</div><div><strong>{s.name}</strong><span>{s.city}, {s.province} · {s.learner_count} learners</span></div><span className={`status ${s.status}`}>{s.status}</span></div>)}
          </article>
        </div>
      </section>
    </main>
  </div>
}

function Metric({icon,color,label,value,detail}:{icon:React.ReactNode;color:string;label:string;value:string|number;detail:string}) {
  return <article className="metric"><div className={`metricIcon ${color}`}>{icon}</div><div><span>{label}</span><strong>{value}</strong><small>{detail}</small></div></article>
}
export default App;

