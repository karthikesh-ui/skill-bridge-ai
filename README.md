# Skill Bridge-AI

<p align="center">
  <strong>A thoughtful career exploration &amp; education roadmap planner for students after 10th standard.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-Flask-3568e8?style=flat-square&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/Frontend-HTML%20%C2%B7%20CSS%20%C2%B7%20Vanilla%20JS-142744?style=flat-square" alt="Frontend">
  <img src="https://img.shields.io/badge/AI-Gemini%20%2B%20Role%20Assistant-147c57?style=flat-square" alt="AI Assistant">
  <img src="https://img.shields.io/badge/Storage-Browser%20localStorage-55667e?style=flat-square" alt="localStorage">
</p>

---

## Overview

**Skill Bridge-AI** helps students explore career possibilities, compare education routes after 10th/12th, discover skill-matched learning resources, and track their own step-by-step roadmap—all in a clean, distraction-free interface without requiring an account.

Instead of predicting outcomes or making eligibility claims, Skill Bridge-AI explains *why* careers match a student's interests, highlights alternative routes (such as options without Mathematics or Biology, or non-B.Tech tracks), and reminds students to verify official institution and exam requirements.

---

## Key Features

- **Interest-Based Career Discovery (`/discovery`)**  
  Interactive multi-step questionnaire covering favorite subjects, activities, career areas, work preferences, and exam comfort—with weighted matching (`subjects: 3`, `activities: 2`, `career_areas: 2`, `work_preference: 1`, `competitive_exams: 1`).
- **44+ Curated Career Roles & Side-by-Side Comparison (`/careers`, `/career-details`)**  
  Searchable, filterable career library with day-to-day snapshots, 11th–12th stream guidance, entrance exams, course options, and a 2-career comparison view.
- **Role AI Assistant (`Ask AI`)**  
  Floating bottom-right assistant on career detail and pathway pages with starter questions, expandable role-specific Q&A, human-like search hints, streaming ChatGPT/Gemini-style responses, and optional live Gemini API fallback (`/api/career/guidance`).
- **Interactive Education Pathways (`/pathway`)**  
  Stage-by-stage timeline with **Expand/Collapse all**, alternative possibilities for each milestone, sticky route-at-a-glance sidebar, stream/exam/starter-plan details, scoped official reference links, and course selection.
- **Route-Aware Personal Roadmap & Skill Tracker (`/roadmap`, `/dashboard`)**  
  Syncs directly with the selected career, course, and route (`Example route` / `Alternative route`), derives education-level locks from the student's profile, updates progress in-place, and includes an interactive per-career skill checklist saved in `localStorage`.
- **Skill-Matched Learning Resources (`/resources`)**  
  Curated, HTTPS learning resources mapped across **110+ skills** so every career role has relevant beginner/intermediate materials, filterable by skill and learning level.
- **Pencil-Sketch Student Atlas UI**  
  Subtle dot-grid paper canvas paired with monochrome, slanted, zig-zag pencil-sketch tech & study line-art elements across page margins and open whitespace.

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python, Flask, `python-dotenv`, optional `google-genai` |
| **Frontend** | Jinja2 Templates, Vanilla JavaScript, Custom CSS (`Outfit` & `DM Sans`) |
| **Data** | Curated JSON datasets (`careers`, `matching`, `pathways`, `skills`, `exams`, extensions) |
| **Persistence** | Browser `localStorage` (profile, discovery answers, selected career/course/route, roadmap & skill checks) |

---

## Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/karthikesh-ui/skill-bridge-ai.git
   cd skill-bridge-ai
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Configure environment (optional for live Gemini guidance)**
   ```bash
   cp .env.example .env
   # Add GEMINI_API_KEY in .env if you want live Gemini responses;
   # otherwise built-in guidance works automatically.
   ```

4. **Run the app**
   ```bash
   python app.py
   ```
   Open **`http://127.0.0.1:5000/`** in your browser.

For detailed setup notes, see [SETUP.md](SETUP.md).

---

## Project Structure

```text
skill-bridge-ai/
├── app.py                     # Flask app & REST/page routes
├── backend/
│   ├── career_engine.py       # Career discovery, matching, course & pathway builder
│   ├── roadmap_engine.py      # Route-aware deterministic roadmap & progress summary
│   ├── resource_engine.py     # Skill-matched & course-specific learning resources
│   ├── recommendation_engine.py
│   └── gemini_service.py      # Optional Gemini API integration with safe fallback
├── data/                      # Curated career, pathway, skill, exam & matching JSONs
├── static/
│   ├── css/styles.css         # Design system, pencil-sketch rails, assistant & timeline UI
│   └── js/
│       ├── app.js             # Shared helpers, localStorage & pencil-sketch decorations
│       ├── assistant.js       # Floating bottom-right Role AI Assistant
│       ├── career.js          # Catalogue, search, comparison & career details
│       ├── pathway.js         # Interactive route timeline, essentials & course picker
│       ├── dashboard.js       # Roadmap timeline, skill tracker & dashboard summary
│       ├── discovery.js       # Multi-step career discovery questionnaire
│       ├── resources.js       # Filterable learning resources view
│       └── home.js            # Landing page categories & showcase
├── templates/                 # Jinja2 HTML templates (base + 9 pages)
└── tests/
    └── test_app.py            # API, matching, pathway, roadmap & resource tests
```

---

## Testing

Run the unit test suite:

```bash
python -m unittest discover -s tests -v
```

---

## Disclaimer

This project is an **educational exploration tool**. Course eligibility, entrance exam rules, dates, and institutional requirements change frequently—always verify details on official institution and examination websites. Do not commit `.env` or API secrets.
