# 🗺️ Skill Roadmap Generator - Complete Documentation

## Overview

The Skill Roadmap Generator is a comprehensive feature that helps users create personalized learning paths for their desired careers. Users can:

- 📋 Select from 5+ predefined career paths
- 🎯 Get step-by-step roadmaps with phases
- 📚 Learn required skills for each phase
- 🛠️ Discover tools and technologies
- 📁 Discover projects to build
- 🎓 Find learning resources
- ⏱️ Track timeline and duration
- ✅ Mark steps as completed
- 📊 Monitor overall progress

---

## Features

### 1. Career Goal Selection
- Browse 5+ predefined career paths
- View difficulty level (Beginner, Intermediate, Advanced)
- See estimated duration (8-14 months)
- Choose based on interests and experience

### 2. Personalized Roadmap Generation
- Automatic generation of step-by-step learning paths
- 4 phases per roadmap:
  - Phase 1: Foundation
  - Phase 2: Core Skills
  - Phase 3: Advanced
  - Phase 4: Specialization

### 3. Comprehensive Step Details
Each step includes:
- **Title & Description**: What you'll learn
- **Duration**: Estimated weeks to complete
- **Skills**: Comma-separated list of skills to master
- **Tools**: Technologies and frameworks
- **Projects**: Practical projects to build
- **Resources**: Learning materials and courses

### 4. Timeline Visualization
- Interactive timeline showing all phases
- Visual progress tracking
- Week-by-week breakdown
- Phase status indicators

### 5. Progress Tracking
- Mark each step as completed
- Automatic progress calculation
- Overall completion percentage
- Status updates (Not Started → In Progress → Completed)

### 6. Multiple Roadmaps
- Create roadmaps for different career paths
- Track progress on multiple goals simultaneously
- Delete completed or unwanted roadmaps

---

## Available Career Paths

### 1. 🐍 Python Developer (Beginner, 12 months)
Learn Python programming and web development with Django.

**Phases:**
1. Python Basics (4 weeks)
2. Object-Oriented Programming (4 weeks)
3. Web Frameworks - Django (6 weeks)
4. Advanced & Deployment (6 weeks)

### 2. 🎨 Frontend Developer (Beginner, 10 months)
Build beautiful, responsive web interfaces with modern frameworks.

**Phases:**
1. HTML & CSS Fundamentals (3 weeks)
2. JavaScript Essentials (4 weeks)
3. React Framework (6 weeks)
4. Advanced & Performance (5 weeks)

### 3. 📊 Data Scientist (Intermediate, 14 months)
Analyze data and build machine learning models.

**Phases:**
1. Python & Data Basics (4 weeks)
2. Data Visualization & EDA (3 weeks)
3. Machine Learning (7 weeks)
4. Deep Learning & Deployment (6 weeks)

### 4. ⚙️ DevOps Engineer (Intermediate, 12 months)
Master infrastructure, deployment, and system operations.

**Phases:**
1. Linux & Networking (4 weeks)
2. Version Control & Collaboration (3 weeks)
3. Containerization & Orchestration (6 weeks)
4. Cloud & Infrastructure (6 weeks)

### 5. 📱 Mobile Developer - React Native (Intermediate, 11 months)
Build cross-platform mobile applications.

**Phases:**
1. React.js Fundamentals (4 weeks)
2. React Native Basics (4 weeks)
3. Building Real Apps (5 weeks)
4. Advanced & Deployment (4 weeks)

---

## How to Use

### Step 1: Access the Roadmap Feature
```
1. Log in to your account
2. Click "🗺️ Roadmap" in the navigation menu
3. Or visit: http://localhost:8000/roadmap/
```

### Step 2: Create a New Roadmap
```
1. Click "Create New Roadmap" button
2. Or click "➕ Create New Roadmap" card
3. Browse available career paths
4. Click "Start Roadmap →" on your chosen path
```

### Step 3: View Your Roadmap
```
1. The roadmap timeline will appear
2. See all phases and steps
3. Review skills, tools, projects, and resources
4. Check timeline and duration
```

### Step 4: Track Progress
```
1. Click "Mark as Complete" on each step
2. Progress bar updates automatically
3. Status changes: Not Started → In Progress → Completed
4. When all steps are done, roadmap is marked as Completed
```

### Step 5: Manage Roadmaps
```
1. Return to "Road maps" to see all your active roadmaps
2. Click "View" to see details
3. Click "Delete" to remove a roadmap
```

---

## Database Schema

### CareerGoal Model
```python
- title (CharField): Career title
- description (TextField): Career description
- icon (CharField): Emoji or icon
- level (CharField): beginner, intermediate, advanced
- duration_months (IntegerField): Total duration
- created_at (DateTimeField): When goal was created
```

### SkillRoadmap Model
```python
- user (ForeignKey): User who created the roadmap
- career_goal (ForeignKey): Selected career path
- status (CharField): not_started, in_progress, completed
- progress_percentage (IntegerField): 0-100%
- started_at (DateTimeField): When roadmap was created
- completed_at (DateTimeField): When roadmap was completed
```

### RoadmapStep Model
```python
- roadmap (ForeignKey): Parent roadmap
- phase (CharField): phase1, phase2, phase3, phase4
- order (IntegerField): Step number in sequence
- title (CharField): Step title
- description (TextField): What to learn
- duration_weeks (IntegerField): Duration in weeks
- skills (TextField): Comma-separated skills
- tools (TextField): Comma-separated tools
- projects (TextField): Project ideas (newline-separated)
- resources (TextField): Resources (newline-separated)
- is_completed (BooleanField): Completion status
- completed_at (DateTimeField): When step was completed
```

---

## API & Views

### URLs
```
/roadmap/                           - List all roadmaps (requires login)
/roadmap/select/                    - Select career goal
/roadmap/generate/<goal_key>/       - Generate roadmap
/roadmap/<id>/                      - View roadmap detail
/roadmap/<id>/complete-step/<step>/ - Mark step complete (POST)
/roadmap/<id>/delete/               - Delete roadmap
```

### Views
- `roadmap_list` - List user's roadmaps
- `select_career_goal` - Career selection page
- `generate_roadmap` - Create new roadmap
- `roadmap_detail` - View roadmap timeline
- `complete_step` - Mark step as completed
- `delete_roadmap` - Delete a roadmap

---

## Roadmap Data Structure

The roadmap feature includes predefined data for each career path with:

```python
{
    'title': 'Career Title',
    'level': 'beginner/intermediate/advanced',
    'duration_months': 12,
    'icon': '🎨',
    'description': 'What you'll learn',
    'phases': [
        {
            'phase': 'phase1',
            'title': 'Phase Title',
            'description': 'Phase description',
            'duration_weeks': 4,
            'skills': 'Skill1, Skill2, Skill3',
            'tools': 'Tool1, Tool2',
            'projects': 'Project 1\nProject 2',
            'resources': 'Resource 1\nResource 2'
        }
        # ... more phases
    ]
}
```

---

## Setup & Installation

### 1. App Configuration
✅ Already configured in `settings.py`:
```python
INSTALLED_APPS = [
    ...
    'roadmap',
]
```

### 2. URLs
✅ Already configured in `job_portal_project/urls.py`:
```python
path('roadmap/', include('roadmap.urls')),
```

### 3. Database
✅ Already migrated:
```bash
python manage.py migrate roadmap
```

### 4. Seed Career Goals (Optional)
```bash
python seed_roadmaps.py
```

Or in Django shell:
```bash
python manage.py shell < seed_roadmaps.py
```

---

## Admin Interface

Manage roadmaps in Django admin:

### URL
```
http://localhost:8000/admin/
```

### Available Admin Panels
1. **Career Goals** - View, edit, create career paths
2. **Skill Roadmaps** - View user roadmaps with progress
3. **Roadmap Steps** - Manage individual steps

### Features
- Search by title or username
- Filter by status, level, career goal
- Inline editing of roadmap steps
- Readonly fields for created/completed dates

---

## Templates

### roadmap_list.html
- Main roadmap dashboard
- Lists user's active roadmaps
- Shows progress and status
- Options to view or delete
- Button to create new roadmap

### select_goal.html
- Career goal selection page
- Displays all available paths
- Shows level and duration
- Submit form to generate roadmap

### roadmap_detail.html
- Timeline visualization
- All roadmap steps with details
- Progress bar and statistics
- Mark steps as complete
- Skills, tools, projects, resources for each step

---

## Customization

### Adding New Career Paths

1. **In views.py**, add to `ROADMAP_DATA`:
```python
'new_career': {
    'title': 'New Career Path',
    'level': 'beginner',
    'duration_months': 12,
    'icon': '🎯',
    'description': 'Description',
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
        },
        # ... more phases
    ]
}
```

2. **Run migrations** if adding new fields
3. **Update templates** if changing layout

### Customizing Timeline Style

Edit `roadmap_detail.html` CSS:
- `.timeline` - Vertical line styling
- `.timeline-marker` - Step number circle
- `.timeline-content` - Step information box
- `.progress-fill` - Progress bar color

### Changing Phases

Edit `PHASE_CHOICES` in `models.py`:
```python
PHASE_CHOICES = [
    ('phase1', 'Phase 1: Foundation'),
    ('phase2', 'Phase 2: Core Skills'),
    ('phase3', 'Phase 3: Advanced'),
    ('phase4', 'Phase 4: Specialization'),
]
```

---

## Features & Roadmap

### ✅ Implemented
- [x] Career goal selection
- [x] Automatic roadmap generation
- [x] Timeline visualization
- [x] Progress tracking
- [x] Multiple roadmaps per user
- [x] Step completion marking
- [x] Admin interface
- [x] Responsive design
- [x] Mobile-friendly UI

### 🔄 Future Enhancements
- [ ] Export roadmap as PDF
- [ ] Share roadmaps with others
- [ ] Community roadmap recommendations
- [ ] Integration with job postings
- [ ] AI-powered roadmap suggestions
- [ ] Roadmap discussion boards
- [ ] Certificate upon completion
- [ ] Estimated time tracking
- [ ] Resource recommendations based on progress
- [ ] Difficulty assessment quiz

---

## Troubleshooting

### Issue: Roadmap page shows 404
**Solution:**
- Ensure `roadmap` is in `INSTALLED_APPS` in settings.py
- Verify `roadmap/urls.py` exists
- Check main `urls.py` includes roadmap routes
- Run `python manage.py check`

### Issue: Can't create roadmap
**Solution:**
- User must be logged in
- Check login_required decorator is working
- Verify career goals exist (run seed script)

### Issue: Progress not updating
**Solution:**
- JavaScript must be enabled
- Check browser console for errors
- Ensure POST requests are allowed
- Verify CSRF token is present in forms

### Issue: Timeline not displaying correctly
**Solution:**
- Clear browser cache
- Check CSS is loaded from static files
- Verify template syntax is correct
- Check database has roadmap steps

---

## Performance Tips

1. **For Large Roadmaps:**
   - Limit steps to 10-15 maximum per roadmap
   - Use pagination for step lists
   - Cache career goals in memory

2. **Database Optimization:**
   - Index on `user` field in SkillRoadmap
   - Index on `is_completed` field in RoadmapStep
   - Consider denormalizing progress_percentage

3. **Frontend Optimization:**
   - Lazy load timeline items
   - Use lighter CSS animations
   - Compress roadmap icons/images
   - Minify CSS and JavaScript

---

## Testing

### Manual Testing Checklist
- [ ] Create new roadmap from each career path
- [ ] Mark steps as complete
- [ ] Verify progress updates
- [ ] Delete roadmap
- [ ] View multiple roadmaps
- [ ] Check admin interface
- [ ] Test on mobile device
- [ ] Verify timeline displays correctly
- [ ] Test progress percentage calculation

### Unit Tests
Create `tests.py` in roadmap app:
```python
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import CareerGoal, SkillRoadmap, RoadmapStep

User = get_user_model()

class RoadmapTestCase(TestCase):
    def test_create_roadmap(self):
        # Test roadmap creation
        pass
    
    def test_mark_complete(self):
        # Test step completion
        pass
    
    def test_progress_calculation(self):
        # Test progress updates
        pass
```

---

## Quick Start Guide

```bash
# 1. Navigate to project
cd job_portal

# 2. Run server
python manage.py runserver

# 3. Seed career goals
python seed_roadmaps.py

# 4. Access feature
# Visit: http://localhost:8000/roadmap/
# Login if needed

# 5. Create roadmap
# Click "Create New Roadmap"
# Select a career path
# Start learning!
```

---

## Files Overview

```
roadmap/
├── models.py           - CareerGoal, SkillRoadmap, RoadmapStep
├── views.py            - All view functions and roadmap data
├── urls.py             - URL routing
├── admin.py            - Django admin configuration
├── migrations/
│   └── 0001_initial.py - Initial schema
└── apps.py             - App configuration

templates/roadmap/
├── roadmap_list.html   - Dashboard and roadmap list
├── select_goal.html    - Career selection page
└── roadmap_detail.html - Timeline and progress

seed_roadmaps.py        - Script to populate career goals
```

---

## Support & Resources

- Django Documentation: https://docs.djangoproject.com/
- Model documentation: https://docs.djangoproject.com/en/4.2/topics/db/models/
- Forms: https://docs.djangoproject.com/en/4.2/topics/forms/
- Admin customization: https://docs.djangoproject.com/en/4.2/ref/contrib/admin/

---

**Version:** 1.0  
**Last Updated:** April 2026  
**Status:** ✅ Production Ready
