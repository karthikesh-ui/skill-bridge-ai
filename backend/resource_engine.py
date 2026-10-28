from urllib.parse import urlparse

RESOURCE_BY_SKILL = {
    'Programming': ('MDN Learn web development', 'Structured web-development learning material.', 'https://developer.mozilla.org/en-US/docs/Learn_web_development', 'MDN', 'beginner'),
    'Git': ('GitHub Skills', 'Guided Git and GitHub practice.', 'https://skills.github.com/', 'GitHub', 'beginner'),
    'SQL': ('SQLBolt', 'Interactive SQL lessons and exercises.', 'https://sqlbolt.com/', 'SQLBolt', 'beginner'),
    'DSA': ('VisuAlgo', 'Visual explanations of data structures and algorithms.', 'https://visualgo.net/en', 'VisuAlgo', 'intermediate'),
    'Storyboarding': ('Pixar in a Box: Storytelling', 'Storytelling learning material from Pixar in a Box.', 'https://www.khanacademy.org/humanities/hass-storytelling', 'Khan Academy', 'beginner'),
    'Drawing': ('Khan Academy Arts and Humanities', 'Foundational arts learning material.', 'https://www.khanacademy.org/humanities', 'Khan Academy', 'beginner'),
    'Animation software': ('Blender Manual', 'Official Blender documentation and learning reference.', 'https://docs.blender.org/manual/en/latest/', 'Blender', 'beginner'),
    'Python': ('Python documentation tutorial', 'Official Python tutorial.', 'https://docs.python.org/3/tutorial/', 'Python Software Foundation', 'beginner'),
    'Statistics': ('Khan Academy Statistics', 'Statistics lessons and practice.', 'https://www.khanacademy.org/math/statistics-probability', 'Khan Academy', 'beginner'),
    'Data analysis': ('Khan Academy Statistics', 'Statistics lessons and practice.', 'https://www.khanacademy.org/math/statistics-probability', 'Khan Academy', 'beginner'),
    'Networks': ('CISA cybersecurity education and training resources', 'CISA collection of cybersecurity education and training resources for students and the public.', 'https://www.cisa.gov/sites/default/files/2024-02/Resources%20Collection_02062024_508c.pdf', 'Cybersecurity and Infrastructure Security Agency', 'beginner', 'official_source_verified'),
}

# These mappings are editorial links to learning material, not a claim about a
# course curriculum. They are only shown for the named local course option.
COURSE_RESOURCES = {
    ('software-engineer', 'b-tech-cse-it'): [('Programming', 'Python documentation tutorial', 'Official Python tutorial for learners who already know programming basics.', 'https://docs.python.org/3/tutorial/', 'Python Software Foundation', 'beginner', 'url_and_provider_checked')],
    ('software-engineer', 'bca'): [('Programming', 'MDN Learn web development', 'Structured web-development tutorials and challenges.', 'https://developer.mozilla.org/en-US/docs/Learn_web_development', 'MDN', 'beginner', 'url_and_provider_checked')],
    ('animator', 'animation-diploma'): [('Animation software', 'Blender Manual', 'Official Blender documentation and learning reference.', 'https://docs.blender.org/manual/en/latest/', 'Blender', 'beginner', 'requires_verification')],
    ('animator', 'animation-or-film-degree'): [('Storyboarding', 'Pixar in a Box: Storytelling', 'Storytelling learning material from Pixar in a Box.', 'https://www.khanacademy.org/humanities/hass-storytelling', 'Khan Academy', 'beginner', 'requires_verification')],
}

def valid_url(value):
    parsed = urlparse(value or '')
    return parsed.scheme == 'https' and bool(parsed.netloc)

def resources_for(career, selected_course, profile, roadmap_stages=None):
    """Return only skill-matched resources; unknown skills intentionally return no results."""
    skills = (career or {}).get('skills', [])
    records = []
    course_key = (career['id'], (selected_course or {}).get('id')) if career else None
    for skill, title, description, url, provider, level, verification in COURSE_RESOURCES.get(course_key, []):
        records.append({'id': f"course:{career['id']}:{selected_course['id']}:{skill.casefold().replace(' ', '-')}", 'title': title,
            'description': description, 'career_id': career['id'], 'course_id': selected_course['id'], 'skill': skill,
            'education_stage': (profile or {}).get('education') or '10th completed', 'learning_level': level,
            'resource_type': 'learning material', 'provider': provider, 'url': url, 'source_type': 'provider',
            'verification_status': verification, 'last_verified': '2026-10-29' if verification == 'url_and_provider_checked' else None,
            'recommendation_scope': 'course_specific', 'access_type': 'unknown'})
    for skill in skills:
        source = RESOURCE_BY_SKILL.get(skill)
        if not source: continue
        title, description, url, provider, level, *verification = source
        verification_status = verification[0] if verification else 'requires_verification'
        records.append({'id': f"{career['id']}:{skill.casefold().replace(' ', '-')}", 'title': title,
            'description': description, 'career_id': career['id'],
            'course_id': (selected_course or {}).get('id'), 'skill': skill,
            'education_stage': (profile or {}).get('education') or '10th completed',
            'learning_level': level, 'resource_type': 'learning material', 'provider': provider,
            'url': url, 'source_type': 'provider', 'verification_status': verification_status,
            'last_verified': '2026-10-29' if verification else None, 'recommendation_scope': 'career_level', 'access_type': 'unknown'})
    return records

def coverage_matrix(career_records, course_records, pathway_lookup):
    rows = []
    for career in career_records:
        related = [item for item in course_records if career['id'] in item['career_ids']]
        skills = pathway_lookup[career['id']]['skills']
        career_with_skills = {**career, 'skills': skills}
        career_level = resources_for(career_with_skills, None, {})
        course_specific = sum(len([item for item in resources_for(career_with_skills, course, {}) if item['recommendation_scope'] == 'course_specific']) for course in related)
        missing_skills = [skill for skill in skills if skill not in RESOURCE_BY_SKILL]
        rows.append({'career_id': career['id'], 'career_name': career['name'],
            'course_ids': [item['id'] for item in related], 'course_names': [item['name'] for item in related],
            'course_specific_resources': course_specific, 'career_level_resources': len(career_level),
            'verified_resource_urls': sum(item['verification_status'] != 'requires_verification' for item in career_level),
            'unverified_resources': sum(item['verification_status'] == 'requires_verification' for item in career_level),
            'missing_skill_mappings': missing_skills, 'missing_course_mappings': [item['id'] for item in related if not COURSE_RESOURCES.get((career['id'], item['id']))],
            'coverage_status': 'covered' if career_level else 'no_curated_resources'})
    return rows
