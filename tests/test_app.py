import unittest
from unittest.mock import patch

from app import app

class AppTests(unittest.TestCase):
    def setUp(self): self.client = app.test_client()

    def test_main_flow(self):
        self.assertEqual(self.client.get('/api/health').json['status'], 'ok')
        careers = self.client.get('/api/careers').json
        self.assertGreaterEqual(len(careers), 40)
        for c in careers:
            detail = self.client.get('/api/career/' + c['id'])
            self.assertEqual(detail.status_code, 200)
            self.assertTrue(detail.json['course_options'])
            path = self.client.post('/api/pathway', json={'career_id': c['id'], 'profile': {}})
            self.assertEqual(path.status_code, 200)
            self.assertTrue(path.json['routes'][0]['stages'])
        matches = self.client.post('/api/career/discover', json={
            'subjects':['Computers', 'Mathematics'],
            'activities':['coding'],
            'career_areas':['Technology'],
            'profile':{'no_math': True, 'no_btech': True}
        }).json
        self.assertTrue(matches['results'] and matches['results'][0]['match'] > 0)
        self.assertTrue(any(m['route_note'] for m in matches['results']))
        path = self.client.post('/api/pathway', json={
            'career_id':'software-engineer','profile':{'no_math':True,'no_btech':True}
        }).json
        self.assertGreaterEqual(len(path['routes']), 2)
        self.assertIn('Without Mathematics', path['personal_note'])
        self.assertIn('prefer not to take B.Tech', path['personal_note'])
        self.assertEqual(self.client.post('/api/career/guidance', json={
            'career_id':'software-engineer'
        }).json['source'], 'fallback')
        for page in ['/','/discovery','/careers','/career-details','/pathway',
                     '/roadmap','/dashboard','/resources','/profile']:
            self.assertEqual(self.client.get(page).status_code, 200, page)

    def test_answer_profiles_rank_relevant_professions(self):
        profiles = [
            ({'subjects': ['Biology'], 'activities': ['helping people'], 'career_areas': ['Healthcare']}, {'doctor', 'nurse', 'pharmacist'}),
            ({'subjects': ['Computers'], 'activities': ['coding'], 'career_areas': ['Technology']}, {'software-engineer', 'ai-engineer', 'cybersecurity', 'web-developer'}),
            ({'subjects': ['Art'], 'activities': ['designing'], 'career_areas': ['Creative/Design/Media']}, {'designer', 'graphic-designer', 'animator', 'interior-designer'}),
            ({'subjects': ['Business/Accounting'], 'activities': ['solving numerical problems'], 'career_areas': ['Business/Commerce']}, {'chartered-accountant', 'accountant', 'financial-analyst', 'finance'}),
            ({'subjects': ['Social Science'], 'activities': ['helping people'], 'career_areas': ['Public Service']}, {'civil-services', 'state-government', 'government-services'}),
            ({'subjects': ['Physics'], 'activities': ['building/repairing things'], 'career_areas': ['Engineering']}, {'mechanical-engineer', 'civil-engineer', 'electrical-engineer', 'electronics-engineer'}),
        ]
        for answers, expected in profiles:
            with self.subTest(answers=answers):
                response = self.client.post('/api/career/discover', json=answers).json
                self.assertTrue(response['results'])
                self.assertTrue(all(item['match'] > 0 for item in response['results']))
                self.assertTrue(expected.intersection(item['id'] for item in response['results']))
                self.assertTrue(all('subjects:' in item['why'] or 'activities:' in item['why'] for item in response['results']))

    def test_unsure_and_empty_answers_do_not_default_to_technology(self):
        response = self.client.post('/api/career/discover', json={
            'subjects': [], 'activities': [], 'career_areas': [],
            'work_preference': 'both', 'competitive_exams': 'unsure',
            'interests': ['computers', 'problems']
        }).json
        self.assertTrue(response['needs_more'])
        self.assertEqual(response['results'], [])
        self.assertEqual(response['related'], [])

    def test_discovery_is_deterministic_and_unsure_is_neutral(self):
        answers = {'subjects': ['Biology'], 'activities': ['helping people'], 'career_areas': ['Healthcare']}
        first = self.client.post('/api/career/discover', json=answers).json
        second = self.client.post('/api/career/discover', json=answers).json
        with_unsure = self.client.post('/api/career/discover', json={**answers, 'competitive_exams': 'unsure'}).json
        self.assertEqual(first, second)
        self.assertEqual([item['id'] for item in first['results']], [item['id'] for item in with_unsure['results']])
        self.assertFalse(set(item['id'] for item in first['results']) & set(item['id'] for item in first['related']))

    def test_every_career_has_matching_skills_exams_and_usable_pathway(self):
        from backend.career_engine import read

        careers = read('careers')
        ids = {item['id'] for item in careers}
        self.assertEqual(len(ids), len(careers))
        self.assertTrue(ids <= set(read('matching')))
        self.assertTrue(ids <= set(read('skills')))
        self.assertTrue(ids <= set(read('exams')))
        self.assertTrue(ids <= set(read('pathways')))
        for career_id in ids:
            detail = self.client.get('/api/career/' + career_id)
            self.assertEqual(detail.status_code, 200, career_id)
            self.assertTrue(detail.json['course_options'], career_id)
            self.assertTrue(detail.json['skills'], career_id)
            self.assertTrue(detail.json['routes'][0]['stages'], career_id)

    def test_course_catalogue_is_referentially_valid_and_course_selection_changes_pathway(self):
        validation = self.client.get('/api/validation').json
        self.assertTrue(validation['valid'], validation['errors'])
        self.assertEqual(validation['career_count'], 44)
        courses = self.client.get('/api/courses').json
        self.assertTrue(courses)
        self.assertTrue(all(item['status'] in {'requires_verification', 'partially_verified'} for item in courses))
        selected = next(item for item in courses if 'software-engineer' in item['career_ids'])
        response = self.client.post('/api/course/select', json={'career_id': 'software-engineer', 'course_id': selected['id']})
        self.assertEqual(response.status_code, 200)
        pathway = self.client.post('/api/pathway', json={'career_id': 'software-engineer', 'course_id': selected['id'], 'profile': {'education': '12th completed'}}).json
        self.assertEqual(pathway['selected_course']['id'], selected['id'])
        self.assertIn('Selected course', [stage['title'] for stage in pathway['routes'][0]['stages']])
        invalid = self.client.post('/api/course/select', json={'career_id': 'doctor', 'course_id': selected['id']})
        self.assertEqual(invalid.status_code, 400)

    def test_roadmap_derives_education_states_and_locks_future_stages(self):
        response = self.client.post('/api/roadmap', json={'career_id': 'software-engineer', 'profile': {'education': 'In 11th'}})
        self.assertEqual(response.status_code, 200)
        stages = response.json['stages']
        self.assertEqual(stages[0]['status'], 'completed')
        self.assertEqual(stages[1]['status'], 'in_progress')
        self.assertEqual(stages[2]['status'], 'locked')
        self.assertTrue(stages[1]['education_stage'])
        later = self.client.post('/api/roadmap', json={'career_id': 'software-engineer', 'profile': {'education': '12th completed'}}).json
        self.assertEqual(later['stages'][1]['status'], 'completed')
        self.assertEqual(later['stages'][2]['status'], 'upcoming')

    def test_resources_are_skill_matched_and_explicitly_unverified(self):
        software = self.client.get('/api/resources?career_id=software-engineer').json
        self.assertTrue(software)
        self.assertTrue(all(item['career_id'] == 'software-engineer' for item in software))
        self.assertTrue(all(item['verification_status'] == 'requires_verification' for item in software))
        self.assertTrue(all(item['url'].startswith('https://') for item in software))
        animator = self.client.get('/api/resources?career_id=animator').json
        self.assertTrue(any(item['skill'] == 'Storyboarding' for item in animator))
        self.assertNotEqual({item['id'] for item in software}, {item['id'] for item in animator})

    def test_course_specific_resources_change_with_the_selected_course(self):
        btech = self.client.get('/api/resources?career_id=software-engineer&course_id=b-tech-cse-it').json
        bca = self.client.get('/api/resources?career_id=software-engineer&course_id=bca').json
        self.assertTrue(any(item['recommendation_scope'] == 'course_specific' for item in btech))
        self.assertTrue(any(item['recommendation_scope'] == 'course_specific' for item in bca))
        self.assertNotEqual({item['id'] for item in btech}, {item['id'] for item in bca})
        self.assertTrue(all(item['career_id'] == 'software-engineer' for item in btech + bca))

    def test_btech_fact_is_scoped_and_other_course_remains_unverified(self):
        btech = self.client.get('/api/course/b-tech-cse-it').json
        self.assertEqual(btech['eligibility']['status'], 'partially_verified')
        self.assertIn('Mathematics', btech['eligibility']['subject_requirements'])
        self.assertEqual(btech['admission']['exam_ids'], ['jee-main'])
        self.assertEqual(btech['sources'][0]['organization'], 'National Testing Agency')
        bsc = self.client.get('/api/course/b-sc-computer-science').json
        self.assertEqual(bsc['eligibility']['status'], 'requires_verification')
        self.assertEqual(bsc['admission']['exam_ids'], [])

    def test_selected_course_pathway_exposes_scoped_guidance_and_sources(self):
        pathway = self.client.post('/api/pathway', json={'career_id': 'software-engineer', 'course_id': 'b-tech-cse-it', 'profile': {'education': '12th completed'}}).json
        self.assertEqual(pathway['course_guidance']['verification_status'], 'partially_verified')
        self.assertEqual(pathway['course_guidance']['admission']['exam_ids'], ['jee-main'])
        self.assertEqual(pathway['course_guidance']['sources'][0]['id'], 'nta-jee-engineering-2026')
        course_stage = next(stage for stage in pathway['routes'][0]['stages'] if stage['title'] == 'Selected course')
        self.assertEqual(course_stage['verification_status'], 'partially_verified')

    def test_additional_btech_pathways_are_scoped_not_universal(self):
        for course_id in ('b-tech-cse', 'b-tech-information-technology'):
            record = self.client.get('/api/course/' + course_id).json
            self.assertEqual(record['status'], 'partially_verified')
            self.assertIn('participating NITs, IIITs and CFTIs', record['eligibility']['summary'])
            self.assertIn('not a universal', record['admission']['method'])
            career_id = record['career_ids'][0]
            pathway = self.client.post('/api/pathway', json={'career_id': career_id, 'course_id': course_id, 'profile': {}})
            self.assertEqual(pathway.status_code, 200)
            self.assertEqual(pathway.json['course_guidance']['verification_status'], 'partially_verified')

    def test_bca_pathway_uses_institution_scoped_ignou_guidance(self):
        record = self.client.get('/api/course/bca').json
        self.assertEqual(record['status'], 'partially_verified')
        self.assertIn('IGNOU', record['eligibility']['summary'])
        self.assertIn('other BCA providers may have different criteria', record['eligibility']['summary'])
        self.assertEqual(record['admission']['exam_ids'], [])
        career_id = record['career_ids'][0]
        pathway = self.client.post('/api/pathway', json={'career_id': career_id, 'course_id': 'bca', 'profile': {}})
        self.assertEqual(pathway.status_code, 200)
        self.assertEqual(pathway.json['course_guidance']['sources'][0]['organization'], 'Indira Gandhi National Open University')
        self.assertEqual(self.client.post('/api/pathway', json={'career_id': career_id, 'course_id': 'missing', 'profile': {}}).status_code, 404)

    def test_resource_coverage_reports_every_career_and_mapping_gap(self):
        rows = self.client.get('/api/resource-coverage').json
        self.assertEqual(len(rows), 44)
        software = next(row for row in rows if row['career_id'] == 'software-engineer')
        self.assertGreater(software['career_level_resources'], 0)
        self.assertIn('bca', software['course_ids'])
        self.assertIn('b-sc-computer-science', software['missing_course_mappings'])
        self.assertTrue(all('coverage_status' in row for row in rows))

    def test_cybersecurity_resource_uses_checked_official_source(self):
        resources = self.client.get('/api/resources?career_id=cybersecurity').json
        cisa = next(item for item in resources if item['skill'] == 'Networks')
        self.assertEqual(cisa['provider'], 'Cybersecurity and Infrastructure Security Agency')
        self.assertEqual(cisa['verification_status'], 'official_source_verified')
        self.assertEqual(cisa['last_verified'], '2026-10-29')

    def test_guidance_uses_gemini_client_when_key_is_present(self):
        from backend.gemini_service import guidance

        with patch.dict('os.environ', {'GEMINI_API_KEY': 'test-key'}):
            with patch('backend.gemini_service.genai') as mock_genai:
                mock_client = mock_genai.Client.return_value
                mock_client.models.generate_content.return_value.text = 'Custom Gemini answer'

                result = guidance({
                    'name': 'Software Engineer',
                    'stream': 'Computer Science',
                    'degree': 'B.Tech Computer Science',
                    'exams': ['JEE'],
                    'skills': ['Python', 'Algorithms']
                }, 'What should I study?', {
                    'stream': 'Computer Science',
                    'degree': 'B.Tech Computer Science',
                    'exams': ['JEE'],
                    'skills': ['Python', 'Algorithms']
                })

                self.assertEqual(result['source'], 'gemini')
                self.assertEqual(result['text'], 'Custom Gemini answer')
                mock_genai.Client.assert_called_once_with(api_key='test-key')

if __name__ == '__main__': unittest.main()
