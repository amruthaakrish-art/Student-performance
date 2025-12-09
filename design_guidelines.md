# Design Guidelines: AI Student Mentor & Gamified Performance Portal

## Design Approach

**Reference-Based: Gaming + Modern Dashboard Fusion**

Drawing inspiration from:
- **Duolingo**: Gamification mechanics, celebration animations, streak tracking
- **Notion**: Clean dashboard organization, sidebar navigation
- **Linear**: Sharp typography, modern minimalist interface
- **Gaming UIs**: Cyberpunk 2077, Valorant (futuristic HUD elements, glowing effects, level progression)

**Core Principle**: Create a futuristic, high-energy gaming experience that makes academic progress feel like leveling up in a game, while maintaining dashboard clarity for data insights.

---

## Typography

**Font Stack**:
- Primary: **Orbitron** (Google Fonts) - Futuristic, tech-inspired headings
- Secondary: **Inter** (Google Fonts) - Clean, readable body text
- Accent: **JetBrains Mono** (Google Fonts) - Stats, XP counters, numerical data

**Hierarchy**:
- Hero/Dashboard Title: Orbitron, 3xl-4xl, bold, letter-spacing wide
- Section Headers: Orbitron, xl-2xl, semibold
- Card Titles: Inter, lg, semibold
- Body Text: Inter, base, regular
- Stats/Numbers: JetBrains Mono, 2xl-3xl, bold
- Button Text: Inter, sm-base, medium

---

## Layout System

**Spacing Primitives**: Tailwind units of **2, 4, 6, 8, 12, 16**
- Tight spacing: `p-2, gap-2` (badges, small elements)
- Standard: `p-4, gap-4, m-4` (cards, buttons)
- Section padding: `p-6, py-8` (content blocks)
- Large gaps: `gap-8, p-12` (dashboard sections)
- Page margins: `p-16` (desktop containers)

**Grid System**:
- Dashboard: 12-column grid (lg:grid-cols-12)
- Sidebar: 3 columns fixed (lg:col-span-3)
- Main content: 9 columns fluid (lg:col-span-9)
- Achievement cards: 3-column grid (md:grid-cols-2 lg:grid-cols-3)
- Quest cards: 2-column grid (md:grid-cols-2)

---

## Component Library

### Navigation & Structure

**Sidebar Navigation** (Fixed Left):
- Width: 280px (desktop)
- Student profile card at top (avatar, name, current level)
- XP progress bar showing level advancement
- Main nav items with icons (Dashboard, Quests, Achievements, Profile, AI Assistant)
- Current streak counter at bottom
- Logout button

**Top Header Bar**:
- Current date/time display
- AI Mood Meter indicator (animated icon)
- Notification bell with quest alerts
- Quick stats bar (Total XP, Current Level, Today's Points)

### Dashboard Components

**Hero Stats Panel** (Full-width):
- Large XP counter with animated glow effect
- Current level badge with metallic gradient border
- Three primary metrics in grid: CGPA (with trend arrow), Attendance %, Study Hours (this week)
- "Level Up Progress" bar spanning full width
- No background image - solid gradient with geometric patterns

**Performance Prediction Card**:
- Animated circular chart (donut/radial)
- Center: Predicted success score percentage
- AI-generated insight text below chart
- "Get AI Suggestions" button

**Quest Board** (2-column grid):
- Daily quest cards with checkbox interaction
- XP reward badge on each card
- Progress indicators for multi-step quests
- "New Quest Available" glow effect
- Icons from Heroicons for quest types

**Achievement Gallery**:
- Badge showcase in 3-column masonry grid
- Locked badges shown as silhouettes with glow
- Unlocked badges with metallic shine effect
- Hover reveals achievement description
- Latest achievement highlighted with pulsing border

**Weekly Insights Chart**:
- Line chart showing performance trend (7 days)
- Gradient fill under the line
- Axis labels with JetBrains Mono
- Comparison markers (above/below average)

### Interactive Elements

**XP Points Display**:
- Large numerical counter with monospace font
- "+XP" animation when points earned
- Particle burst effect on level up
- Progress ring around current level badge

**AI Assistant Popup**:
- Modal overlay with backdrop blur
- Chat-style interface (message bubbles)
- AI avatar icon (robot/brain illustration)
- Suggestion cards with action buttons
- "Ask AI" input field at bottom

**Celebration Effects**:
- Confetti animation overlay (CSS particles)
- Screen flash effect (brief glow)
- Achievement unlock modal (centered, large badge reveal)
- Sound wave visual indicator

### Forms & Inputs

**Profile Setup Form**:
- Multi-step wizard (3 steps: Personal Info, Academic Data, Goals)
- Progress stepper at top
- Input fields with neon border on focus
- Dropdown selects for subjects/interests
- Range sliders for study hours preference
- Submit button with loading state

**Login Page**:
- Centered card (max-w-md)
- Futuristic frame border with corner accents
- Email/password inputs with icon prefixes
- "Remember me" checkbox
- Animated background (geometric shapes floating)

### Data Visualization

**Leaderboard Table**:
- Rank, Avatar, Name, XP, Level columns
- Top 3 rows highlighted with medal icons
- Current user row with distinct border
- Alternating row treatment for readability

**Progress Bars**:
- Rounded, thick bars (h-4)
- Gradient fill with animated shimmer
- Percentage label inside bar
- Glow effect on full completion

---

## Images

**Login/Landing Page**:
- Hero background: Abstract circuit board pattern or neural network visualization (full viewport)
- Style: Dark background with neon accent lines, digital/tech aesthetic

**Dashboard**:
- No hero image
- Profile avatar: Student photo (circular, 80x80px)
- Achievement badges: Custom illustrations (64x64px icons)
- AI Assistant avatar: Robot/AI brain icon (48x48px)
- Quest icons: Use Heroicons library

**Easter Egg Animations**:
- Trophy illustrations for milestone achievements
- Rocket ship animation for "exceptional performance"
- Star burst graphics for daily streak records

---

## Interaction Patterns

**Micro-interactions**:
- Button press: Scale down slightly (transform: scale(0.98))
- Card hover: Lift effect (shadow elevation increase)
- Badge unlock: Scale up + rotate animation (0.5s)
- XP gain: Number counter animation (count up effect)

**Navigation**:
- Sidebar items: Icon slides right on hover, accent line appears on left
- Active state: Full-width accent bar on left edge
- Page transitions: Fade in/out (0.2s)

**Feedback**:
- Success actions: Brief green glow pulse
- Quest completion: Checkmark with bounce animation
- Level up: Full-screen overlay with badge reveal (1.5s total)

---

## Accessibility

- All interactive elements keyboard navigable
- Focus states with visible outline rings
- ARIA labels on icon-only buttons
- Form inputs with associated labels
- Sufficient contrast ratios maintained
- Motion-reduced mode for animations (prefers-reduced-motion)