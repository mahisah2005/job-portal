# ⚡ Skill Roadmap Generator - Quick Reference

## 🚀 Get Started in 60 Seconds

### Step 1: Start Server
```bash
cd job_portal
python manage.py runserver
```

### Step 2: Access Roadmap
```
http://localhost:8000/roadmap/
(Login required)
```

### Step 3: Create Roadmap
1. Click "Create New Roadmap"
2. Select a career path (Python, Frontend, Data Scientist, etc.)
3. Click "Start Roadmap →"
4. View your personalized timeline!

### Step 4: Track Progress
- Click "Mark as Complete" on each step
- Watch progress bar update automatically
- Monitor overall completion percentage

---

## 📋 Available Career Paths

| Career | Level | Duration | Icon |
|--------|-------|----------|------|
| Python Developer | Beginner | 12 months | 🐍 |
| Frontend Developer | Beginner | 10 months | 🎨 |
| Data Scientist | Intermediate | 14 months | 📊 |
| DevOps Engineer | Intermediate | 12 months | ⚙️ |
| Mobile Developer (RN) | Intermediate | 11 months | 📱 |

---

## 🎯 Features at a Glance

✅ **5+ Career Paths** - Choose from predefined careers  
✅ **4-Phase Roadmaps** - Foundation → Core → Advanced → Specialization  
✅ **Comprehensive Details** - Skills, tools, projects, resources  
✅ **Visual Timeline** - Phase-by-phase breakdown  
✅ **Progress Tracking** - Mark steps as completed  
✅ **Multiple Roadmaps** - Create for different careers  
✅ **Responsive Design** - Works on all devices  
✅ **Admin Panel** - Manage roadmaps and goals  

---

## 🔧 Setup

### Installation
```bash
# App already configured in settings.py
# Run migrations
python manage.py migrate roadmap

# (Optional) Seed career goals
python seed_roadmaps.py
```

### Navigation
- **Homepage:** http://localhost:8000/roadmap/
- **Select Goal:** http://localhost:8000/roadmap/select/
- **View Roadmap:** http://localhost:8000/roadmap/<id>/
- **Admin:** http://localhost:8000/admin/

---

## 📚 Each Step Includes

Every roadmap step contains:

```
Title & Description
├── Skills to Learn (e.g., Python, Functions, OOP)
├── Tools & Technologies (e.g., VS Code, Git)
├── Projects to Build (e.g., Calculator, Web App)
└── Learning Resources (e.g., Books, courses, tutorials)

Plus:
├── Estimated Duration (in weeks)
├── Timeline Position (Week X - Week Y)
└── Completion Status (Mark when done)
```

---

## 🎓 Example: Python Developer Path

### Phase 1: Foundation (4 weeks)
- Python Basics
- Variables, loops, functions
- Projects: Calculator, To-Do List
- Resources: Python Docs, Codecademy

### Phase 2: OOP (4 weeks)
- Classes, inheritance, polymorphism
- Projects: Bank Account System
- Resources: OOP Books

### Phase 3: Django (6 weeks)
- Models, views, templates, ORM
- Projects: Blog Platform, E-Commerce
- Resources: Django Docs, Real Python

### Phase 4: Advanced (6 weeks)
- Testing, Docker, CI/CD
- Projects: Production API, Docker deployment
- Resources: Two Scoops of Django

---

## 🖱️ UI Components

### Timeline Visualization
- **Vertical Line:** Shows progression through phases
- **Numbered Circles:** Current step position
- **Colored Boxes:** Step details and completion status
- **Checkmark:** Marks completed steps
- **Progress Bar:** Overall completion percentage

### Cards & Buttons
- **Card Design:** Glass-morphism with backdrop blur
- **Hover Effects:** Lift and highlight on hover
- **Primary Button:** Use for main actions (Start, Complete)
- **Secondary Button:** Use for delete/secondary actions

### Progress Indicators
- **Progress Bar:** Shows % completion
- **Status Badge:** Not Started / In Progress / Completed
- **Week Counter:** Week X - Week Y on timeline
- **Percentage Display:** Current % complete

---

## 🔀 URLs & Routes

```
GET  /roadmap/                      List roadmaps
GET  /roadmap/select/               Choose career goal
POST /roadmap/select/               Create roadmap
GET  /roadmap/<id>/                 View roadmap detail
POST /roadmap/<id>/complete-step/   Mark step complete
GET  /roadmap/<id>/delete/          Delete roadmap
```

---

## 💾 Database Models

### CareerGoal
```
- title: Career title
- description: Career description
- icon: Emoji
- level: beginner/intermediate/advanced
- duration_months: Total duration
```

### SkillRoadmap
```
- user: User who created it
- career_goal: Selected career
- status: not_started/in_progress/completed
- progress_percentage: 0-100%
- started_at: Creation date
- completed_at: Completion date
```

### RoadmapStep
```
- roadmap: Parent roadmap
- phase: phase1/2/3/4
- order: Step number
- title: Step name
- description: What to learn
- duration_weeks: Duration
- skills, tools, projects, resources: Content
- is_completed: Completion flag
- completed_at: Completion date
```

---

## 🧪 Testing

### Manual Testing Checklist
- [ ] Create roadmap for each career
- [ ] Mark steps as complete
- [ ] Verify progress % updates
- [ ] Delete and recreate roadmap
- [ ] View multiple active roadmaps
- [ ] Check admin interface
- [ ] Test on mobile/tablet
- [ ] Verify timeline displays
- [ ] Test all buttons/forms

### Test Data
```bash
python seed_roadmaps.py  # Populate 5 career goals
```

---

## 📱 Mobile Responsive

- **Grid Layout:** Adjusts from 3 columns → 1 column
- **Timeline:** Adapted for small screens
- **Buttons:** Full-width on mobile
- **Text:** Readable font sizes on all devices
- **Navigation:** Accessible menu on mobile

---

## 🎨 Customization

### Adding New Career Path

In `views.py`, add to `ROADMAP_DATA`:

```python
'new_career_key': {
    'title': 'New Career',
    'icon': '🎯',
    'level': 'beginner',
    'duration_months': 12,
    'description': 'Learn new career',
    'phases': [
        {
            'phase': 'phase1',
            'title': 'Phase 1',
            'description': '...',
            'duration_weeks': 4,
            'skills': 'Skill1, Skill2',
            'tools': 'Tool1, Tool2',
            'projects': 'Project1\nProject2',
            'resources': 'Resource1\nResource2'
        }
    ]
}
```

### Customizing Colors
In template CSS:
- `var(--primary)`: Primary color (gradient accent)
- `#fff`: White text
- `rgba(255,255,255,0.5)`: Secondary text
- Modify gradient colors in `.goal-card:hover`

---

## 🚨 Troubleshooting

| Issue | Solution |
|-------|----------|
| 404 on /roadmap/ | Check INSTALLED_APPS includes 'roadmap' |
| Can't create roadmap | Must be logged in |
| Progress not updating | Refresh page or clear browser cache |
| Timeline looks broken | Check CSS loaded, clear cache |
| Database errors | Run `python manage.py migrate` |

---

## 📞 Support

**Files:**
- Documentation: `ROADMAP_DOCUMENTATION.md`
- This guide: `ROADMAP_QUICK_REFERENCE.md`

**Admin:**
- Manage goals/roadmaps: http://localhost:8000/admin/

**Seed Script:**
```bash
python seed_roadmaps.py
```

---

## ✨ Key Highlights

🎯 **Personalized** - Each user gets own roadmaps  
📈 **Progressive** - Phases build on each other  
🛠️ **Practical** - Every step has real projects  
📚 **Educational** - Resources for continuous learning  
⏱️ **Time-Aware** - Knows how long each step takes  
✅ **Trackable** - Mark progress, see completion %  
🎨 **Beautiful** - Modern glass-morphism UI  
📱 **Responsive** - Works on all screen sizes  

---

## 🏆 Best Practices

1. **Start with Foundation phase** - Build solid basics first
2. **Complete phases sequentially** - Don't skip ahead
3. **Build ALL projects** - Theory + practice = mastery
4. **Use provided resources** - Curated for each step
5. **Track progress** - Mark steps as you complete them
6. **Stay consistent** - Weekly practice > cramming
7. **Join communities** - Learn from others on same path

---

**Version:** 1.0 | **Status:** ✅ Ready to Use | **Last Updated:** April 2026
