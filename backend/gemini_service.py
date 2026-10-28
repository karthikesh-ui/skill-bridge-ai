import os

try:
    from google import genai
except ModuleNotFoundError:  # pragma: no cover - optional dependency handled at runtime
    genai = None


def guidance(career, question, pathway, selected_course=None, profile=None):
    course_text = selected_course['name'] if selected_course else 'the listed course options'
    fallback = f"Curated career information: {career['name']} may suit your interests. Start by reviewing {pathway['stream']}. Compare {course_text}, practice {', '.join(pathway['skills'][:2])}, and verify eligibility, admission, recognition and exam requirements from official sources."
    key = os.getenv('GEMINI_API_KEY', '').strip()
    if not key or key == 'your_api_key_here':
        return {'text': fallback, 'source': 'fallback'}

    prompt = (f"You are a friendly career explainer for an Indian student. Use ONLY the supplied curated data. "
              f"career={career['name']}; stream={pathway['stream']}; courses={pathway['degree']}; "
              f"selected_course={selected_course or 'none'}; profile={profile or {}}; exams={pathway['exams']}; skills={pathway['skills']}. "
              f"All eligibility, duration, admission, recognition and institution details are status=requires_verification unless explicitly sourced. "
              f"Student question: {question[:500]}. Do not invent facts, dates, fees, cutoffs, institutions, eligibility or outcomes. "
              f"Say 'Information requires official verification' when data is missing. Keep under 130 words.")

    try:
        if genai is None:
            raise RuntimeError('google-genai package is not installed')

        client = genai.Client(api_key=key)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )

        answer = getattr(response, 'text', None)
        if not answer:
            candidates = getattr(response, 'candidates', []) or []
            for candidate in candidates:
                parts = getattr(getattr(candidate, 'content', None), 'parts', []) or []
                for part in parts:
                    text = getattr(part, 'text', None)
                    if text:
                        answer = text
                        break
                if answer:
                    break

        if not answer:
            raise ValueError('Gemini returned no text content')

        return {'text': answer, 'source': 'gemini'}
    except Exception:
        return {'text': fallback, 'source': 'fallback'}
