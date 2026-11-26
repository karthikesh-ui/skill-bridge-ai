import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'data'

MATCH_WEIGHTS = {
    'subjects': 3,
    'activities': 2,
    'career_areas': 2,
    'work_preference': 1,
    'competitive_exams': 1,
}

def read(name):
    data = json.loads((DATA / f'{name}.json').read_text(encoding='utf-8'))
    extensions = []
    for extension_name in ('career_extensions', 'career_additions'):
        extension_path = DATA / f'{extension_name}.json'
        if extension_path.exists():
            extensions.extend(json.loads(extension_path.read_text(encoding='utf-8')))
    if name == 'careers':
        return data + [{key: value for key, value in item.items() if key not in ('matching', 'stream', 'degree', 'exams', 'skills', 'preparation', 'experience', 'alternative', 'courses')} for item in extensions]
    if name == 'matching':
        data.update({item['id']: item['matching'] for item in extensions})
    elif name == 'skills':
        data.update({item['id']: item['skills'] for item in extensions})
    elif name == 'exams':
        data.update({item['id']: item['exams'] for item in extensions})
    elif name == 'pathways':
        for item in extensions:
            course_options = [
                {'name': course, 'note': 'Illustrative option only. Confirm recognition, eligibility, fees and admission details with official institution sources.'}
                for course in item['courses']
            ]
            common_stages = [
                {'title': 'After 10th / current stage', 'detail': f"After 10th, compare subject combinations and recognized entry-level options related to {item['category'].lower()}.", 'alternatives': item['alternative']},
                {'title': '11th–12th / preparation', 'detail': item['stream'], 'alternatives': 'Subject combinations and admission rules vary; verify current official requirements.'},
                {'title': 'Course / further study', 'detail': item['degree'], 'alternatives': item['alternative']},
                {'title': 'Skills', 'detail': ', '.join(item['skills']), 'alternatives': 'Build skills through appropriate study and supervised practice.'},
                {'title': 'Practical experience', 'detail': item['experience'], 'alternatives': 'Choose a safe, supervised project or learning activity.'},
                {'title': 'Career exploration', 'detail': item['name'], 'alternatives': 'Role titles and entry requirements vary between employers and regions.'},
            ]
            alternate_stages = [dict(stage) for stage in common_stages]
            alternate_stages[2] = {'title': 'Alternative route', 'detail': item['alternative'], 'alternatives': item['degree']}
            data[item['id']] = {
                'overview': item['description'],
                'stream': item['stream'],
                'degree': item['degree'],
                'exams': item['exams'],
                'skills': item['skills'],
                'preparation': item['preparation'],
                'routes': [{'name': 'Example route', 'stages': common_stages}, {'name': 'Alternative route', 'stages': alternate_stages}],
                'course_options': course_options,
                'decision_help': 'These are illustrative routes, not admission guarantees. Compare current official rules, recognition and costs before deciding.',
                'starter_actions': [f"Explore {item['courses'][0]}", f"Practise {item['skills'][0]}", item['preparation']],
            }
    return data

def career(career_id):
    item = next((c for c in read('careers') if c['id'] == career_id), None)
    if not item:
        return None
    if item['id'] == 'animator':
        item['role_description'] = ('An animator creates sequential images, known as frames, to simulate movement for films, television, video games, commercials, and digital media. They translate scripts, storyboards, and creative briefs into expressive character acting, motion graphics, or visual effects across 2D, 3D, or stop-motion formats.')
    else:
        label = item.get('name', 'This career').lower()
        short_description = str(item.get('description') or 'a specialised area of work').rstrip('.')
        day_to_day = str(item.get('day_to_day') or '').rstrip('.')
        item['role_description'] = f"The {label} role focuses on {short_description.lower()}, including work such as {day_to_day.lower()}."
    return item

VALID_STATUSES = {'verified', 'partially_verified', 'requires_verification', 'unavailable', 'outdated'}

COURSE_FACTS = {
    'b-tech-cse-it': {
        'eligibility': {'status': 'partially_verified', 'summary': 'For participating NITs, IIITs and CFTIs, NTA describes Physics and Mathematics as compulsory qualifying subjects plus one of Chemistry, Biotechnology, Biology or a Technical Vocational subject. Other institutions and states may use different criteria.', 'subject_requirements': ['Physics', 'Mathematics', 'One of Chemistry, Biotechnology, Biology or Technical Vocational subject'], 'official_source_ids': ['nta-jee-engineering-2026']},
        'admission': {'status': 'partially_verified', 'method': 'JEE Main is used for participating NITs, IIITs and CFTIs; it is not a universal B.Tech admission requirement.', 'exam_ids': ['jee-main']},
        'sources': [{'id': 'nta-jee-engineering-2026', 'title': 'NTA Engineering Exam', 'url': 'https://www.nta.ac.in/Engineeringexam', 'organization': 'National Testing Agency', 'source_type': 'official examination authority', 'claim': 'Scope and qualifying-subject criteria for participating B.E./B.Tech admissions.', 'checked_on': '2026-10-29', 'admission_cycle': '2026', 'verification_status': 'partially_verified'}],
        'status': 'partially_verified',
    },
    'b-tech-cse': {
        'eligibility': {'status': 'partially_verified', 'summary': 'For participating NITs, IIITs and CFTIs, NTA describes Physics and Mathematics as compulsory qualifying subjects plus one of Chemistry, Biotechnology, Biology or a Technical Vocational subject. Other institutions and states may use different criteria.', 'subject_requirements': ['Physics', 'Mathematics', 'One of Chemistry, Biotechnology, Biology or Technical Vocational subject'], 'official_source_ids': ['nta-jee-engineering-2026']},
        'admission': {'status': 'partially_verified', 'method': 'JEE Main is used for participating NITs, IIITs and CFTIs; it is not a universal B.Tech admission requirement.', 'exam_ids': ['jee-main']},
        'sources': [{'id': 'nta-jee-engineering-2026', 'title': 'NTA Engineering Exam', 'url': 'https://www.nta.ac.in/Engineeringexam', 'organization': 'National Testing Agency', 'source_type': 'official examination authority', 'claim': 'Scope and qualifying-subject criteria for participating B.E./B.Tech admissions.', 'checked_on': '2026-10-29', 'admission_cycle': '2026', 'verification_status': 'partially_verified'}],
        'status': 'partially_verified',
    },
    'b-tech-information-technology': {
        'eligibility': {'status': 'partially_verified', 'summary': 'For participating NITs, IIITs and CFTIs, NTA describes Physics and Mathematics as compulsory qualifying subjects plus one of Chemistry, Biotechnology, Biology or a Technical Vocational subject. Other institutions and states may use different criteria.', 'subject_requirements': ['Physics', 'Mathematics', 'One of Chemistry, Biotechnology, Biology or Technical Vocational subject'], 'official_source_ids': ['nta-jee-engineering-2026']},
        'admission': {'status': 'partially_verified', 'method': 'JEE Main is used for participating NITs, IIITs and CFTIs; it is not a universal B.Tech admission requirement.', 'exam_ids': ['jee-main']},
        'sources': [{'id': 'nta-jee-engineering-2026', 'title': 'NTA Engineering Exam', 'url': 'https://www.nta.ac.in/Engineeringexam', 'organization': 'National Testing Agency', 'source_type': 'official examination authority', 'claim': 'Scope and qualifying-subject criteria for participating B.E./B.Tech admissions.', 'checked_on': '2026-10-29', 'admission_cycle': '2026', 'verification_status': 'partially_verified'}],
        'status': 'partially_verified',
    },
    'bca': {
        'eligibility': {'status': 'partially_verified', 'summary': 'IGNOU’s Bachelor of Computer Applications (ODL) page lists 10+2 or equivalent, or a pass in Diploma in Commercial Practice or equivalent. This applies to IGNOU’s programme only; other BCA providers may have different criteria.', 'subject_requirements': [], 'official_source_ids': ['ignou-bca-odl-2026']},
        'admission': {'status': 'partially_verified', 'method': 'This record describes IGNOU BCA (ODL) eligibility only. It does not establish an entrance-exam requirement or admission route for BCA at other institutions.', 'exam_ids': []},
        'sources': [{'id': 'ignou-bca-odl-2026', 'title': 'IGNOU Bachelor of Computer Applications (ODL)', 'url': 'https://www.ignou.ac.in/schools/programme/BCA_NEW', 'organization': 'Indira Gandhi National Open University', 'source_type': 'official institution programme page', 'claim': 'Eligibility for IGNOU BCA (ODL), scoped to the named programme.', 'checked_on': '2026-10-29', 'admission_cycle': 'current page checked 2026-10-29', 'verification_status': 'partially_verified'}],
        'status': 'partially_verified',
    },
}

def course_id(name):
    """Stable local identifier for a curated course label, not an official course code."""
    return re.sub(r'(^-|-$)', '', re.sub(r'[^a-z0-9]+', '-', str(name).casefold())) or 'course'

def courses():
    """Build a transparent course catalogue from the existing curated pathway data.

    Current records do not include institution-level eligibility or source evidence, so
    every such field remains explicitly marked as requiring official verification.
    """
    records = {}
    for career_id, pathway in read('pathways').items():
        for option in pathway.get('course_options', []):
            name = option['name']
            identifier = course_id(name)
            record = records.setdefault(identifier, {
                'id': identifier,
                'name': name,
                'level': 'unspecified',
                'career_ids': [],
                'duration': {'value': None, 'unit': 'years', 'status': 'requires_verification'},
                'eligibility': {'status': 'requires_verification', 'summary': 'Information requires verification with the institution or official authority.', 'subject_requirements': [], 'official_source_ids': []},
                'admission': {'status': 'requires_verification', 'method': None, 'exam_ids': []},
                'recognition': {'status': 'requires_verification'},
                'skills': [],
                'career_outcomes': [],
                'sources': [],
                'status': 'requires_verification',
            })
            if career_id not in record['career_ids']:
                record['career_ids'].append(career_id)
            career_data = pathway.get('skills', [])
            for skill in career_data:
                if skill not in record['skills']:
                    record['skills'].append(skill)
            career_name = career(career_id)['name']
            if career_name not in record['career_outcomes']:
                record['career_outcomes'].append(career_name)
    for identifier, facts in COURSE_FACTS.items():
        if identifier in records:
            records[identifier].update(facts)
    return sorted(records.values(), key=lambda item: item['name'])

def course(identifier):
    return next((item for item in courses() if item['id'] == identifier), None)

def pathway_data(career_id):
    """Return a pathway with stable course IDs and explicit verification labels."""
    info = read('pathways').get(career_id)
    if not info:
        return None
    return {**info, 'course_options': [
        {**option, 'id': course_id(option['name']), 'status': 'requires_verification',
         'verification_note': 'Information requires verification with the institution or official authority.'}
        for option in info.get('course_options', [])
    ]}

def validate_data():
    """Validate local referential integrity without claiming external verification."""
    errors = []
    career_records = read('careers')
    ids = [item.get('id') for item in career_records]
    if len(ids) != len(set(ids)):
        errors.append('Career IDs must be unique.')
    pathways, matches, skills, exams = read('pathways'), read('matching'), read('skills'), read('exams')
    for identifier in ids:
        if identifier not in pathways: errors.append(f'{identifier}: missing pathway')
        if identifier not in matches: errors.append(f'{identifier}: missing matching data')
        if identifier not in skills: errors.append(f'{identifier}: missing skills data')
        if identifier not in exams: errors.append(f'{identifier}: missing exam guidance')
        if not pathways.get(identifier, {}).get('course_options'): errors.append(f'{identifier}: missing course options')
    catalog = courses()
    course_ids = [item['id'] for item in catalog]
    if len(course_ids) != len(set(course_ids)):
        errors.append('Course IDs must be unique.')
    for item in catalog:
        if item['status'] not in VALID_STATUSES: errors.append(f"{item['id']}: invalid status")
        if not item['career_ids'] or any(identifier not in ids for identifier in item['career_ids']):
            errors.append(f"{item['id']}: invalid career relationship")
    return {'valid': not errors, 'errors': errors, 'career_count': len(ids), 'course_count': len(catalog)}

def discover(answers):
    """Rank careers by normalized overlap; this is an exploration aid, not a probability."""
    answer_fields = {
        'subjects': answers.get('subjects') or [],
        'activities': answers.get('activities') or [],
        'career_areas': answers.get('career_areas') or [],
    }
    for field, values in answer_fields.items():
        if isinstance(values, str):
            answer_fields[field] = [values]
        answer_fields[field] = {str(value).strip().casefold() for value in answer_fields[field] if str(value).strip()}
    work_preference = str(answers.get('work_preference') or '').strip().casefold()
    exam_interest = str(answers.get('competitive_exams') or '').strip().casefold()
    profile = answers.get('profile') or {}
    no_math = bool(profile.get('no_math'))
    no_biology = bool(profile.get('no_biology'))
    no_btech = bool(profile.get('no_btech'))
    results = []
    has_answers = any(answer_fields.values())
    if not has_answers:
        return {
            'results': [],
            'related': [],
            'needs_more': True,
            'message': 'Choose one or more subjects, activities, or areas to get personalized suggestions.',
        }
    paths = read('pathways')
    matching_profiles = read('matching')
    for c in read('careers'):
        matching = matching_profiles.get(c['id'], {})
        denominator = sum(MATCH_WEIGHTS[field] for field, values in answer_fields.items() if values)
        denominator += MATCH_WEIGHTS['work_preference'] if work_preference in ('practical', 'theoretical', 'both') else 0
        denominator += MATCH_WEIGHTS['competitive_exams'] if exam_interest in ('interested', 'not interested') else 0
        weighted_score = 0
        matched = {}
        for field, answers_for_field in answer_fields.items():
            options = matching.get(field, [])
            if answers_for_field and options:
                option_map = {str(value).casefold(): value for value in options}
                shared = sorted(answers_for_field.intersection(option_map), key=str.casefold)
                matched[field] = [option_map[value] for value in shared]
                weighted_score += MATCH_WEIGHTS[field] * len(shared) / len(answers_for_field)
        if work_preference in ('practical', 'theoretical', 'both'):
            if work_preference in matching.get('preferences', []):
                weighted_score += MATCH_WEIGHTS['work_preference']
        if exam_interest in ('interested', 'not interested'):
            if matching.get('competitive_exams_possible') == (exam_interest == 'interested'):
                weighted_score += MATCH_WEIGHTS['competitive_exams']
        if weighted_score == 0:
            continue
        advice = []
        data = paths[c['id']]
        if no_math and c['category'] == 'Engineering':
            advice.append('Engineering admission often has subject requirements. Check the latest official rules and compare other routes.')
        if no_biology and c['id'] in ('doctor', 'nurse', 'pharmacist', 'physiotherapist', 'medical-lab-technologist'):
            advice.append('Healthcare courses may require Biology or other science subjects. Check each course’s current rules.')
        if no_btech and 'B.Tech' in data['degree']:
            advice.append('You prefer a route outside B.Tech. Compare the other course options shown in the pathway.')
        if answers.get('education') in ('In 11th', '12th completed', 'In college'):
            advice.append('You can start from your current education stage; you do not need to restart at 10th.')
        matched_labels = [
            f"subjects: {', '.join(matched.get('subjects', [])) or 'none matched'}",
            f"activities: {', '.join(matched.get('activities', [])) or 'none matched'}",
        ]
        if matched.get('career_areas'):
            matched_labels.append(f"career areas: {', '.join(matched['career_areas'])}")
        if work_preference in matching.get('preferences', []):
            matched_labels.append(f"work preference: {work_preference}")
        if exam_interest in ('interested', 'not interested') and matching.get('competitive_exams_possible') == (exam_interest == 'interested'):
            matched_labels.append(f"exam preference: {exam_interest}")
        normalized_score = weighted_score / denominator if denominator else 0
        results.append({**c, 'match': round(normalized_score, 4),
                        'why': 'Matched ' + '; '.join(matched_labels) + '.',
                        'route_note': ' '.join(advice),
                        'course_preview': [x['name'] for x in data['course_options'][:2]],
                        'matched_subjects': matched.get('subjects', []),
                        'matched_activities': matched.get('activities', [])})
    results.sort(key=lambda result: (-result['match'], result['name']))
    return {
        'results': results[:6],
        'related': results[6:12],
        'needs_more': len(results) < 4,
        'message': 'Add another subject, activity, or career area for more personalized suggestions.' if len(results) < 4 else '',
    }

def build_pathway(career_id, profile, selected_course_id=None):
    c = career(career_id)
    if not c:
        return None
    info = pathway_data(career_id)
    selected_course = None
    if selected_course_id:
        selected_course = course(selected_course_id)
        if not selected_course or career_id not in selected_course['career_ids']:
            return None
    stage = profile.get('education') or '10th completed'
    notes = [f'Your current stage: {stage}. Begin with the step relevant to you.']
    if selected_course:
        notes.append(f"Selected course: {selected_course['name']}. Its eligibility, duration, recognition and admission process require official verification.")
    if profile.get('no_math'):
        notes.append('Without Mathematics, verify each course’s subject requirements and compare alternative routes.')
    if profile.get('no_biology'):
        notes.append('Without Biology, verify requirements for any healthcare course before applying.')
    if profile.get('no_btech'):
        notes.append('You prefer not to take B.Tech; explore the other courses listed below.')
    notes.append('Admission and exam rules can change; confirm them with official sources.')
    routes = []
    for route in info['routes']:
        stages = [dict(item) for item in route['stages']]
        if selected_course:
            eligibility = selected_course['eligibility']
            admission = selected_course['admission']
            stages.insert(2, {
                'title': 'Selected course',
                'detail': f"{selected_course['name']}. {eligibility.get('summary') or 'Eligibility information requires official verification.'}",
                'alternatives': admission.get('method') or 'Admission route information requires verification with the institution or official authority.',
                'verification_status': selected_course['status'],
            })
        routes.append({**route, 'stages': stages})
    return {'career': c, **info, 'routes': routes, 'selected_course': selected_course,
            'course_guidance': {'eligibility': selected_course['eligibility'] if selected_course else None,
                                'admission': selected_course['admission'] if selected_course else None,
                                'sources': selected_course['sources'] if selected_course else [],
                                'verification_status': selected_course['status'] if selected_course else 'requires_verification'},
            'personal_note': ' '.join(notes)}
