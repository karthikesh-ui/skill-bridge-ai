"""Deterministic roadmap state. It never infers eligibility or completion."""

EDUCATION_LEVELS = {
    'Before 10th': 0, '10th completed': 1, 'In 11th': 2, 'In 12th': 3,
    '12th completed': 4, 'Diploma': 5, 'In college': 5, 'Undergraduate': 5,
    'Postgraduate': 6, 'Completed degree': 7, 'Other': 0,
}
VALID_STATUSES = {'locked', 'upcoming', 'in_progress', 'completed', 'not_applicable'}


def education_level(stage):
    return EDUCATION_LEVELS.get(stage, 0)


def _base_status(index, level, course_selected):
    if index == 0:
        return 'completed' if level >= 1 else 'in_progress'
    if index == 1:
        if level >= 4:
            return 'completed'
        if level in (2, 3):
            return 'in_progress'
        return 'locked' if level < 2 else 'upcoming'
    if index == 2:
        if level < 4:
            return 'locked'
        return 'in_progress' if course_selected and level >= 5 else 'upcoming'
    return 'upcoming' if level >= 4 else 'locked'


def build_roadmap(pathway, profile, saved_statuses=None, route_index=0):
    """Combine profile-derived states with user progress without allowing impossible states."""
    level = education_level((profile or {}).get('education') or '10th completed')
    course_selected = bool(pathway.get('selected_course'))
    saved_statuses = saved_statuses or []
    routes = pathway.get('routes') or []
    try:
        idx = int(route_index or 0)
    except (TypeError, ValueError):
        idx = 0
    idx = max(0, min(idx, len(routes) - 1)) if routes else 0
    active_route = routes[idx] if routes else {'name': 'Example route', 'stages': []}
    stages = active_route.get('stages') or []
    resolved = []
    for index, stage in enumerate(stages):
        derived = _base_status(index, level, course_selected)
        saved = saved_statuses[index] if index < len(saved_statuses) else None
        education_stage = index in (0, 1)
        status = derived
        reason = ''
        if education_stage:
            reason = 'This status is derived from your education profile.'
        elif derived == 'locked':
            reason = 'Complete or update the earlier education stage in your profile before this step.'
        elif saved in {'in_progress', 'completed'} and derived != 'locked':
            status = saved
        if index == 2 and not course_selected:
            reason = 'Select a course to tailor this stage. Course eligibility requires official verification.'
        resolved.append({
            **stage,
            'index': index,
            'status': status,
            'derived_status': derived,
            'education_stage': education_stage,
            'locked_reason': reason,
            'action': 'Update education profile' if education_stage else ('Select a course' if index == 2 and not course_selected else 'Find relevant resources'),
        })
    applicable = [item for item in resolved if item['status'] != 'not_applicable']
    completed = sum(item['status'] == 'completed' for item in applicable)
    return {
        'stages': resolved,
        'route_index': idx,
        'route_name': active_route.get('name', 'Example route'),
        'routes': [{'index': i, 'name': r.get('name', f'Route {i + 1}')} for i, r in enumerate(routes)],
        'skills': pathway.get('skills', []),
        'exams': pathway.get('exams', ''),
        'preparation': pathway.get('preparation', ''),
        'summary': {
            'total': len(applicable),
            'completed': completed,
            'in_progress': sum(item['status'] == 'in_progress' for item in applicable),
            'upcoming': sum(item['status'] == 'upcoming' for item in applicable),
            'locked': sum(item['status'] == 'locked' for item in applicable),
            'not_applicable': 0,
            'percent': round(100 * completed / len(applicable)) if applicable else 0,
            'formula': 'completed applicable stages / total applicable stages × 100',
        },
    }
