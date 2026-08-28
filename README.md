# SkoloFeed

SkoloFeed is a school communication and content platform for South African schools. It supports a multi-school system with a central platform super admin, school admins, parents, and students.

## Platform scope

- Multi-school architecture with `school_id` scoping on every school-specific resource
- Super Admin web dashboard for managing schools and platform content
- School Admin dashboard for managing students, parents, posts, notifications, and moderation
- Parent and student mobile app experience with a clean school feed
- Post types: text, images, video, announcements, and audience targeting
- Comments and likes on approved posts
- Push notifications for urgent or important school messages
- RBAC roles: `SUPER_ADMIN`, `SCHOOL_ADMIN`, `PARENT`, `STUDENT`

## User model

### Super Admin
- Create schools and manage platform-wide settings
- Activate or deactivate schools
- View usage and activity across the platform
- Create global or selected-school announcements
- Manage school admin accounts

### School Admin
- Manage their own school only
- Create posts and upload media
- Choose the audience for a post
- Moderate comments
- Approve or reject content
- Link parents to students

### Parent
- Register under a school
- View content for their children’s school
- Comment on enabled posts
- Receive relevant notifications

### Student
- View approved school posts and announcements
- Receive school notifications
- Access student-oriented content only

## Data model summary

```text
School
├── School Admin
├── Parent
├── Student
├── ParentStudentRelationship
├── Post
│   ├── PostMedia
│   ├── PostAudience
│   └── Comment
├── Notification
└── User
```

## Role-based access rules

Every request must validate:
1. User identity
2. Role
3. School membership
4. Permission for the requested action

Example:
- A school admin can only create content for their own `school_id`
- A parent can only view posts for schools connected to their child
- A super admin can view platform-wide analytics and manage all schools

## Backend API support

The backend includes:
- `/api/v1/schools` for school registration and management
- `/api/v1/posts` for school announcements and feed publishing
- `/api/v1/posts/{post_id}/like` and `DELETE /api/v1/posts/{post_id}/like`
- `/api/v1/students` for student create/list flows
- `/api/v1/parents` for parent creation and linking
- `/api/v1/comments` for comments on posts
- `/api/v1/notifications` for push-ready notifications
- `/api/v1/dashboard/stats` for admin metrics

## Flutter app

The mobile app includes a family feed, categories, announcements, and interactive like toggling. It is designed for parents and students to consume school-approved content from their connected school.

## Admin dashboard

The React dashboard shows school metrics, moderation queues, onboarding, and activity at a glance.

## Auth0 gateway

The Node.js service provides Auth0-ready configuration and profile checks for admin and user sessions. It supports the intended universal login flow and RBAC permissions.

## Docker and local launch

```bash
cp .env.example .env
docker compose up --build
```

Open:
- Flutter app: http://localhost:8080
- Admin dashboard: http://localhost:3000
- Backend docs: http://localhost:8000/docs
- Auth health: http://localhost:4000/health

## Architecture

See `docs/architecture.md` for the platform diagrams and approval flow.
