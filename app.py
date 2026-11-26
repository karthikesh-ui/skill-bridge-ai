from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv
from backend.career_engine import read, career, courses, course, discover, build_pathway, pathway_data, validate_data
from backend.roadmap_engine import build_roadmap
from backend.resource_engine import resources_for, coverage_matrix
from backend.gemini_service import guidance
load_dotenv()
app = Flask(__name__)
PAGES = ['index','discovery','careers','career-details','pathway','roadmap','dashboard','resources','profile']
@app.get('/')
def home(): return render_template('index.html', page='index')
@app.get('/<page>')
def page(page):
    if page not in PAGES: return jsonify(error='Page not found'),404
    return render_template(page+'.html', page=page)
@app.get('/api/health')
def health(): return jsonify(status='ok')
@app.get('/api/careers')
def careers(): return jsonify(read('careers'))
@app.get('/api/career/<career_id>')
def career_details(career_id):
    c=career(career_id)
    return jsonify({**c,**pathway_data(career_id), 'matching': read('matching').get(career_id, {})}) if c else (jsonify(error='Career not found'),404)
@app.get('/api/courses')
def course_list(): return jsonify(courses())
@app.get('/api/course/<course_id>')
def course_details(course_id):
    item=course(course_id)
    return jsonify(item) if item else (jsonify(error='Course not found'),404)
@app.post('/api/course/select')
def course_select():
    body=request.get_json(silent=True) or {}
    career_id, course_id = body.get('career_id'), body.get('course_id')
    item=course(course_id)
    if not career(career_id): return jsonify(error='Career not found'),404
    if not item or career_id not in item['career_ids']:
        return jsonify(error='This course is not available for the selected career.'),400
    return jsonify(selected_course=item, career_id=career_id)
@app.get('/api/validation')
def data_validation(): return jsonify(validate_data())
@app.get('/api/resources')
def resource_list():
    career_id=request.args.get('career_id')
    c=career(career_id) if career_id else None
    selected_course=course(request.args.get('course_id')) if request.args.get('course_id') else None
    if career_id and not c: return jsonify(error='Career not found'),404
    if selected_course and career_id not in selected_course['career_ids']:
        return jsonify(error='This course is not available for the selected career.'),400
    return jsonify(resources_for({**c, 'skills': pathway_data(career_id)['skills']} if c else None, selected_course, {'education': request.args.get('education')}) if c else [])
@app.get('/api/resource-coverage')
def resource_coverage():
    return jsonify(coverage_matrix(read('careers'), courses(), read('pathways')))
@app.post('/api/career/discover')
def career_discover():
    body=request.get_json(silent=True) or {}
    return jsonify(discover(body))
@app.post('/api/pathway')
def pathway():
    body=request.get_json(silent=True) or {}
    result=build_pathway(body.get('career_id'), body.get('profile') or {}, body.get('course_id'))
    return jsonify(result) if result else (jsonify(error='Career or course not found'),404)
@app.post('/api/roadmap')
def roadmap():
    body=request.get_json(silent=True) or {}
    pathway_data = build_pathway(body.get('career_id'), body.get('profile') or {}, body.get('course_id'))
    if not pathway_data: return jsonify(error='Career or course not found'),404
    return jsonify({'career': pathway_data['career'], 'selected_course': pathway_data['selected_course'],
                    **build_roadmap(pathway_data, body.get('profile') or {}, body.get('statuses') or [], body.get('route_index', 0))})
@app.post('/api/career/guidance')
def career_guidance():
    body=request.get_json(silent=True) or {}; cid=body.get('career_id')
    c=career(cid)
    if not c: return jsonify(error='Career not found'),404
    selected_course=course(body.get('course_id')) if body.get('course_id') else None
    if selected_course and cid not in selected_course['career_ids']:
        return jsonify(error='This course is not available for the selected career.'),400
    return jsonify(guidance(c, str(body.get('question','What should I do next?')), pathway_data(cid), selected_course, body.get('profile') or {}))
if __name__ == '__main__': app.run(debug=True, port=5000)
