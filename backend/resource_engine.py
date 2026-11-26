from urllib.parse import urlparse

RESOURCE_BY_SKILL = {
    # Technology & Computing
    'Programming': ('MDN Learn web development', 'Structured web-development learning material.', 'https://developer.mozilla.org/en-US/docs/Learn_web_development', 'MDN', 'beginner'),
    'Git': ('GitHub Skills', 'Guided Git and GitHub practice.', 'https://skills.github.com/', 'GitHub', 'beginner'),
    'SQL': ('SQLBolt', 'Interactive SQL lessons and exercises.', 'https://sqlbolt.com/', 'SQLBolt', 'beginner'),
    'DSA': ('VisuAlgo', 'Visual explanations of data structures and algorithms.', 'https://visualgo.net/en', 'VisuAlgo', 'intermediate'),
    'Python': ('Python documentation tutorial', 'Official Python tutorial.', 'https://docs.python.org/3/tutorial/', 'Python Software Foundation', 'beginner'),
    'Machine learning': ('Google Machine Learning Crash Course', 'Interactive introduction to machine learning concepts and practice.', 'https://developers.google.com/machine-learning/crash-course', 'Google Developers', 'intermediate'),
    'HTML': ('MDN HTML basics', 'Foundational HTML structure and semantic markup lessons.', 'https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content', 'MDN', 'beginner'),
    'CSS': ('MDN CSS first steps', 'Styling, layout, and responsive design fundamentals.', 'https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics', 'MDN', 'beginner'),
    'JavaScript': ('MDN JavaScript first steps', 'Core JavaScript syntax, DOM, and interactivity.', 'https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting', 'MDN', 'beginner'),
    'Accessibility': ('web.dev Learn Accessibility', 'Practical guide to building accessible websites for everyone.', 'https://web.dev/learn/accessibility', 'web.dev', 'beginner'),
    'Linux': ('Linux Journey', 'Beginner-friendly interactive lessons on the Linux command line and system basics.', 'https://linuxjourney.com/', 'Linux Journey', 'beginner'),
    'Security fundamentals': ('Khan Academy Internet & Cybersecurity', 'Core concepts in online security, encryption, and cyber defense.', 'https://www.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:online-data-security', 'Khan Academy', 'beginner'),
    'Networks': ('CISA cybersecurity education and training resources', 'CISA collection of cybersecurity education and training resources for students and the public.', 'https://www.cisa.gov/sites/default/files/2024-02/Resources%20Collection_02062024_508c.pdf', 'Cybersecurity and Infrastructure Security Agency', 'beginner', 'official_source_verified'),
    'Networking basics': ('Khan Academy The Internet', 'How IP addresses, DNS, packets, and routing work.', 'https://www.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:the-internet', 'Khan Academy', 'beginner'),
    'Spreadsheets': ('Microsoft Excel training', 'Free video tutorials for formulas, tables, and data organization.', 'https://support.microsoft.com/en-us/excel', 'Microsoft Support', 'beginner'),
    'Visualization': ('Data Visualization with Khan Academy & Observable', 'Principles of clear charts, graphs, and visual storytelling.', 'https://www.khanacademy.org/math/statistics-probability/displaying-describing-data', 'Khan Academy', 'beginner'),
    'Testing': ('web.dev Learn Testing', 'Introduction to software testing concepts and automated checks.', 'https://web.dev/learn/testing', 'web.dev', 'intermediate'),
    'Troubleshooting': ('Google IT Support Fundamentals', 'Structured troubleshooting methodology for hardware and software.', 'https://grow.google/certificates/it-support/', 'Grow with Google', 'beginner'),

    # Data, Math & Science
    'Statistics': ('Khan Academy Statistics', 'Statistics lessons and practice.', 'https://www.khanacademy.org/math/statistics-probability', 'Khan Academy', 'beginner'),
    'Data analysis': ('Khan Academy Statistics', 'Statistics lessons and practice.', 'https://www.khanacademy.org/math/statistics-probability', 'Khan Academy', 'beginner'),
    'Data collection': ('Khan Academy Study Design', 'How surveys, samples, and observational data are collected reliably.', 'https://www.khanacademy.org/math/statistics-probability/designing-studies', 'Khan Academy', 'beginner'),
    'Data interpretation': ('Khan Academy Analyzing Categorical & Quantitative Data', 'Reading distributions, trends, and statistical summaries.', 'https://www.khanacademy.org/math/statistics-probability/analyzing-categorical-data', 'Khan Academy', 'beginner'),
    'Quantitative aptitude': ('Khan Academy Quantitative Reasoning', 'Arithmetic, ratios, percentages, and algebraic problem solving.', 'https://www.khanacademy.org/math/algebra', 'Khan Academy', 'beginner'),
    'Biology': ('Khan Academy Biology', 'Foundational biology lessons covering cells, genetics, and physiology.', 'https://www.khanacademy.org/science/biology', 'Khan Academy', 'beginner'),
    'Chemistry': ('Khan Academy Chemistry', 'Atomic structure, chemical reactions, stoichiometry, and organic basics.', 'https://www.khanacademy.org/science/chemistry', 'Khan Academy', 'beginner'),
    'Environmental science': ('Khan Academy Environmental Science', 'Ecosystems, sustainability, pollution, and environmental systems.', 'https://www.khanacademy.org/science/ap-college-environmental-science', 'Khan Academy', 'beginner'),
    'Food science': ('FAO Food Safety & Nutrition Resources', 'Introductory guides on food composition, safety, and nutrition.', 'https://www.fao.org/nutrition/en/', 'FAO', 'beginner'),
    'Laboratory practice': ('LabXchange Virtual Labs', 'Free interactive lab simulations and experimental technique guides.', 'https://www.labxchange.org/', 'LabXchange', 'beginner'),

    # Engineering, Electronics & Trades
    'CAD': ('Autodesk TinkerCAD Learn', 'Hands-on 3D design and CAD modeling tutorials for beginners.', 'https://www.tinkercad.com/learn', 'Autodesk', 'beginner'),
    'Mechanics': ('Khan Academy Physics: Forces & Motion', 'Core mechanics, kinematics, work, and energy lessons.', 'https://www.khanacademy.org/science/physics/forces-newtons-laws', 'Khan Academy', 'beginner'),
    'Materials': ('MIT OpenCourseWare Materials Science', 'Introduction to engineering materials, properties, and selection.', 'https://ocw.mit.edu/courses/3-091-introduction-to-solid-state-chemistry-fall-2018/', 'MIT OpenCourseWare', 'intermediate'),
    'Surveying': ('NPTEL Surveying Course', 'University-level lectures on land surveying, leveling, and measurements.', 'https://nptel.ac.in/courses/105104101', 'NPTEL', 'intermediate'),
    'Structures': ('NPTEL Structural Analysis', 'Fundamentals of trusses, beams, and structural stability.', 'https://nptel.ac.in/courses/105105166', 'NPTEL', 'intermediate'),
    'Circuits': ('Khan Academy Circuit Analysis', 'Voltage, current, resistance, and basic circuit laws.', 'https://www.khanacademy.org/science/electrical-engineering/ee-circuit-analysis-topic', 'Khan Academy', 'beginner'),
    'Circuit fundamentals': ('All About Circuits Textbook', 'Free structured textbook on DC/AC circuits and components.', 'https://www.allaboutcircuits.com/textbook/', 'All About Circuits', 'beginner'),
    'Circuit reading': ('SparkFun How to Read a Schematic', 'Step-by-step guide to reading electronic circuit diagrams.', 'https://learn.sparkfun.com/tutorials/how-to-read-a-schematic', 'SparkFun', 'beginner'),
    'Electronics': ('Khan Academy Electrical Engineering', 'Semiconductors, amplifiers, signals, and digital electronics.', 'https://www.khanacademy.org/science/electrical-engineering', 'Khan Academy', 'beginner'),
    'Engineering basics': ('NPTEL Engineering Foundations', 'Open engineering courses from Indian Institutes of Technology.', 'https://nptel.ac.in/', 'NPTEL', 'beginner'),
    'Electrical safety': ('OSHA Electrical Safety Guide', 'Essential safety practices when working with electrical systems.', 'https://www.osha.gov/electrical', 'OSHA', 'beginner'),
    'Soldering safety': ('SparkFun How to Solder', 'Through-hole soldering technique and workshop safety.', 'https://learn.sparkfun.com/tutorials/how-to-solder-through-hole-soldering', 'SparkFun', 'beginner'),
    'Wiring basics': ('All About Circuits Practical Wiring', 'Safe wiring principles, color codes, and connections.', 'https://www.allaboutcircuits.com/textbook/direct-current/', 'All About Circuits', 'beginner'),
    'Tool safety': ('NIOSH Workplace & Tool Safety', 'Safe handling and maintenance of workshop tools and equipment.', 'https://www.cdc.gov/niosh/topics/machine/', 'NIOSH', 'beginner'),
    'Vehicle systems': ('NPTEL Automotive Engineering', 'Overview of engines, transmissions, braking, and vehicle dynamics.', 'https://nptel.ac.in/courses/107106088', 'NPTEL', 'intermediate'),
    'Diagnostics': ('Khan Academy Troubleshooting & Systems Thinking', 'Systematic fault isolation and diagnostic reasoning.', 'https://www.khanacademy.org/computing/computers-and-internet', 'Khan Academy', 'beginner'),
    'Quality control': ('ASQ Quality Basics', 'Introduction to inspection, quality assurance, and standards.', 'https://asq.org/quality-resources/quality-assurance-vs-control', 'ASQ', 'beginner'),
    'Quality systems': ('ASQ Quality Management Systems', 'How quality frameworks and continuous improvement work.', 'https://asq.org/quality-resources/quality-management-system', 'ASQ', 'intermediate'),
    'Safety': ('OSHA Safety & Health Topics', 'Foundational workplace and operational safety guidelines.', 'https://www.osha.gov/topics', 'OSHA', 'beginner'),

    # Healthcare & Life Sciences
    'Anatomy': ('Khan Academy Human Anatomy & Physiology', 'Organ systems, tissues, and human body functions.', 'https://www.khanacademy.org/science/health-and-medicine/human-anatomy-and-physiology', 'Khan Academy', 'beginner'),
    'Patient care': ('WHO OpenWHO Training Courses', 'Free public health and patient-care learning modules.', 'https://openwho.org/', 'World Health Organization', 'beginner'),
    'Clinical reasoning': ('Khan Academy Health & Medicine', 'Case-based understanding of symptoms, diagnosis, and care.', 'https://www.khanacademy.org/science/health-and-medicine', 'Khan Academy', 'intermediate'),
    'Pharmacology': ('OpenStax Anatomy & Medicine Resources', 'Free peer-reviewed science and health textbooks.', 'https://openstax.org/subjects/science', 'OpenStax', 'intermediate'),
    'Dispensing': ('WHO Good Pharmacy Practice', 'Standards and principles of safe medicine dispensing.', 'https://www.who.int/teams/health-product-policy-and-standards/standards-and-specifications/good-pharmacy-practice', 'World Health Organization', 'intermediate'),
    'Rehabilitation principles': ('WHO Rehabilitation Resources', 'Introduction to physical therapy, mobility, and recovery support.', 'https://www.who.int/news-room/fact-sheets/detail/rehabilitation', 'World Health Organization', 'beginner'),

    # Design, Media & Creative
    'Storyboarding': ('Pixar in a Box: Storytelling', 'Storytelling learning material from Pixar in a Box.', 'https://www.khanacademy.org/humanities/hass-storytelling', 'Khan Academy', 'beginner'),
    'Drawing': ('Khan Academy Arts and Humanities', 'Foundational arts learning material.', 'https://www.khanacademy.org/humanities', 'Khan Academy', 'beginner'),
    'Animation software': ('Blender Manual', 'Official Blender documentation and learning reference.', 'https://docs.blender.org/manual/en/latest/', 'Blender', 'beginner'),
    'User research': ('Nielsen Norman Group UX Research', 'Practical articles on user interviews, usability, and research.', 'https://www.nngroup.com/topic/user-research/', 'Nielsen Norman Group', 'beginner'),
    'Wireframes': ('Figma Learn Design', 'Free design lessons on wireframing, layouts, and UI components.', 'https://www.figma.com/resource-library/what-is-wireframing/', 'Figma', 'beginner'),
    'Prototyping': ('Figma Prototyping Guide', 'Interactive prototyping and user flow testing basics.', 'https://help.figma.com/hc/en-us/articles/360040314193-Guide-to-prototyping-in-Figma', 'Figma', 'beginner'),
    'Design awareness': ('Figma Design Basics', 'Core visual design principles: hierarchy, contrast, and balance.', 'https://www.figma.com/resource-library/design-basics/', 'Figma', 'beginner'),
    'Design research': ('Interaction Design Foundation Articles', 'Open-access guides on human-centered design research.', 'https://www.interaction-design.org/literature/topics/design-research', 'IxDF', 'beginner'),
    'Design software': ('Figma Help Center & Tutorials', 'Step-by-step tutorials for modern digital design tools.', 'https://help.figma.com/hc/en-us', 'Figma', 'beginner'),
    'Layout': ('web.dev Learn Design & Layout', 'Grid systems, alignment, and visual rhythm in page layouts.', 'https://web.dev/learn/design', 'web.dev', 'beginner'),
    'Typography': ('Google Fonts Knowledge', 'Clear guides on typefaces, readability, and typographic pairing.', 'https://fonts.google.com/knowledge', 'Google Fonts', 'beginner'),
    'Spatial planning': ('MIT OpenCourseWare Architecture & Design', 'Foundations of spatial composition and architectural thinking.', 'https://ocw.mit.edu/courses/architecture/', 'MIT OpenCourseWare', 'intermediate'),
    'Spatial thinking': ('Khan Academy Geometry', 'Visualizing 2D/3D shapes, proportions, and spatial relationships.', 'https://www.khanacademy.org/math/geometry', 'Khan Academy', 'beginner'),
    'Visual research': ('Google Arts & Culture', 'Explore art movements, visual history, and global design archives.', 'https://artsandculture.google.com/', 'Google Arts & Culture', 'beginner'),
    'Editing': ('DaVinci Resolve Training', 'Free official video and audio editing tutorials.', 'https://www.blackmagicdesign.com/products/davinciresolve/training', 'Blackmagic Design', 'beginner'),
    'Timing': ('Pixar in a Box: Animation', 'Principles of timing, spacing, and motion in animation.', 'https://www.khanacademy.org/computing/pixar/animate', 'Khan Academy', 'beginner'),

    # Business, Finance, Law & Public Service
    'Accounting': ('Khan Academy Accounting & Financial Statements', 'Balance sheets, income statements, and accounting fundamentals.', 'https://www.khanacademy.org/economics-finance-domain/core-finance/accounting-and-financial-stateme', 'Khan Academy', 'beginner'),
    'Accounting basics': ('OpenStax Principles of Accounting', 'Free comprehensive introductory accounting textbook.', 'https://openstax.org/details/books/principles-financial-accounting', 'OpenStax', 'beginner'),
    'Bookkeeping': ('Khan Academy Core Finance', 'Ledgers, cash flow, and everyday financial record keeping.', 'https://www.khanacademy.org/economics-finance-domain/core-finance', 'Khan Academy', 'beginner'),
    'Taxation': ('Income Tax India E-Filing Tutorials', 'Official taxpayer education guides and filing basics.', 'https://www.incometax.gov.in/iec/foportal/', 'Income Tax Department', 'intermediate'),
    'Auditing': ('OpenStax Business & Finance', 'Free textbooks covering internal controls, ethics, and finance.', 'https://openstax.org/subjects/business', 'OpenStax', 'intermediate'),
    'Financial analysis': ('Khan Academy Finance & Capital Markets', 'Interest, valuation, risk, and financial decision making.', 'https://www.khanacademy.org/economics-finance-domain/core-finance', 'Khan Academy', 'beginner'),
    'Current affairs': ('PIB Press Information Bureau', 'Official Indian government news, policies, and public updates.', 'https://pib.gov.in/', 'Press Information Bureau', 'beginner'),
    'General studies': ('NCERT Official Textbooks (ePathshala)', 'Free official NCERT textbooks across history, civics, and geography.', 'https://ncert.nic.in/textbook.php', 'NCERT', 'beginner'),
    'Reasoning': ('Khan Academy Logic & Reasoning', 'Structured deductive, inductive, and analytical reasoning.', 'https://www.khanacademy.org/math/geometry/hs-geo-foundations', 'Khan Academy', 'beginner'),
    'Analysis': ('Khan Academy Macroeconomics & Policy', 'Analyzing economic and social indicators.', 'https://www.khanacademy.org/economics-finance-domain/macroeconomics', 'Khan Academy', 'beginner'),
    'Argumentation': ('Khan Academy Reading & Rhetoric', 'Evaluating claims, evidence, and structured arguments.', 'https://www.khanacademy.org/ela', 'Khan Academy', 'beginner'),
    'Research': ('Purdue OWL Research & Citation', 'How to evaluate sources, synthesize findings, and cite accurately.', 'https://owl.purdue.edu/owl/research_and_citation/resources.html', 'Purdue OWL', 'beginner'),
    'Ethics': ('Markkula Center Applied Ethics', 'Case studies and frameworks for ethical decision-making.', 'https://www.scu.edu/ethics/', 'Santa Clara University', 'beginner'),

    # Communication, Education & Professional Skills
    'Communication': ('Khan Academy Effective Communication', 'Clear speaking, active listening, and structured expression.', 'https://www.khanacademy.org/college-careers-more/career-content', 'Khan Academy', 'beginner'),
    'Clear communication': ('MindTools Communication Skills', 'Practical guides for clear, empathetic everyday communication.', 'https://www.mindtools.com/page8.html', 'MindTools', 'beginner'),
    'Client communication': ('HubSpot Academy Service & Communication', 'Free lessons on listening to client needs and clear updates.', 'https://academy.hubspot.com/', 'HubSpot Academy', 'beginner'),
    'Customer communication': ('HubSpot Academy Customer Service', 'Free training on helpful, patient customer communication.', 'https://academy.hubspot.com/courses/customer-service', 'HubSpot Academy', 'beginner'),
    'Customer research': ('Nielsen Norman Group User Interviews', 'How to ask open-ended questions and understand user needs.', 'https://www.nngroup.com/articles/user-interviews/', 'Nielsen Norman Group', 'beginner'),
    'Interviewing': ('Columbia Journalism Interviewing Guide', 'Practical tips for preparing and conducting structured interviews.', 'https://owl.purdue.edu/owl/subject_specific_writing/journalism_and_journalistic_writing/index.html', 'Purdue OWL', 'beginner'),
    'Listening': ('MindTools Active Listening', 'Techniques for attentive listening and summarizing.', 'https://www.mindtools.com/az4wxv7/active-listening', 'MindTools', 'beginner'),
    'Writing': ('Purdue OWL General Writing', 'Grammar, clarity, structure, and academic/professional writing.', 'https://owl.purdue.edu/owl/general_writing/index.html', 'Purdue OWL', 'beginner'),
    'Clear writing': ('PlainLanguage.gov Guidelines', 'How to write clearly and concisely for any audience.', 'https://www.plainlanguage.gov/guidelines/', 'PlainLanguage.gov', 'beginner'),
    'Technical writing': ('Google Technical Writing Courses', 'Free structured courses on clear engineering and technical docs.', 'https://developers.google.com/tech-writing', 'Google Developers', 'beginner'),
    'Documentation': ('Write the Docs Guide', 'Best practices for organizing and maintaining clear documentation.', 'https://www.writethedocs.org/guide/', 'Write the Docs', 'beginner'),
    'Report writing': ('Purdue OWL Workplace & Report Writing', 'Structuring clear findings, summaries, and recommendations.', 'https://owl.purdue.edu/owl/subject_specific_writing/professional_technical_writing/index.html', 'Purdue OWL', 'beginner'),
    'Language': ('NCERT Language Textbooks', 'Foundational language reading, grammar, and comprehension.', 'https://ncert.nic.in/textbook.php', 'NCERT', 'beginner'),
    'Language proficiency': ('British Council LearnEnglish', 'Free reading, writing, grammar, and speaking practice.', 'https://learnenglish.britishcouncil.org/', 'British Council', 'beginner'),
    'Teaching': ('DIKSHA Teacher & Student Portal', 'National digital infrastructure for teaching and learning resources.', 'https://diksha.gov.in/', 'Ministry of Education India', 'beginner'),
    'Inclusive teaching': ('UNESCO Inclusive Education Resources', 'Guides on supporting diverse learners in the classroom.', 'https://www.unesco.org/en/education/inclusion', 'UNESCO', 'beginner'),
    'Learning adaptation': ('Khan Academy Growth Mindset & Study Skills', 'Strategies for adapting study methods to different learners.', 'https://www.khanacademy.org/college-careers-more/learnstorm-growth-mindset-activities', 'Khan Academy', 'beginner'),
    'Subject knowledge': ('SWAYAM Free Online Courses', 'Government of India portal for school and college subject courses.', 'https://swayam.gov.in/', 'SWAYAM', 'beginner'),
    'Subject expertise': ('NPTEL & SWAYAM Subject Courses', 'In-depth subject lectures across science, commerce, and humanities.', 'https://swayam.gov.in/', 'SWAYAM', 'intermediate'),
    'Audience awareness': ('Purdue OWL Audience Analysis', 'Adapting tone, depth, and examples to your audience.', 'https://owl.purdue.edu/owl/general_writing/the_writing_process/audience_analysis/index.html', 'Purdue OWL', 'beginner'),
    'Cultural awareness': ('UNESCO Intercultural Competences', 'Understanding diverse cultural perspectives and communication.', 'https://www.unesco.org/en', 'UNESCO', 'beginner'),
    'Accuracy': ('Khan Academy Precision & Checking Work', 'Building habits for verifying numbers, facts, and details.', 'https://www.khanacademy.org/math', 'Khan Academy', 'beginner'),
    'Record keeping': ('OpenStax Organizational & Record Basics', 'Structured habits for accurate logs, files, and records.', 'https://openstax.org/subjects/business', 'OpenStax', 'beginner'),
    'Observation': ('Khan Academy Scientific Method', 'How careful observation and note-taking drive discovery.', 'https://www.khanacademy.org/science/high-school-biology/hs-biology-foundations/hs-biology-and-the-scientific-method/a/the-science-of-biology', 'Khan Academy', 'beginner'),
    'Field observation': ('National Geographic Citizen Science', 'Field observation guides and structured environmental logging.', 'https://education.nationalgeographic.org/resource/citizen-science/', 'National Geographic', 'beginner'),
    'Critical thinking': ('Khan Academy Critical Thinking & Logic', 'Evaluating assumptions, evidence, and alternative explanations.', 'https://www.khanacademy.org/humanities', 'Khan Academy', 'beginner'),
    'Problem solving': ('Khan Academy Problem Solving', 'Breaking complex problems into smaller testable steps.', 'https://www.khanacademy.org/math', 'Khan Academy', 'beginner'),
    'Process thinking': ('ASQ Process Improvement Basics', 'Mapping workflows step-by-step to spot bottlenecks.', 'https://asq.org/quality-resources/process-analysis', 'ASQ', 'beginner'),
    'Planning': ('Khan Academy Career & Goal Planning', 'Setting realistic milestones and organizing study schedules.', 'https://www.khanacademy.org/college-careers-more/career-content', 'Khan Academy', 'beginner'),
    'Patience': ('MindTools Emotional Intelligence', 'Building patience, composure, and steady focus under pressure.', 'https://www.mindtools.com/az852f2/emotional-intelligence', 'MindTools', 'beginner'),
    'Service': ('HubSpot Academy Service Fundamentals', 'Principles of helpful, reliable service and follow-through.', 'https://academy.hubspot.com/', 'HubSpot Academy', 'beginner'),
    'Teamwork': ('MindTools Team Management & Collaboration', 'Working effectively in groups and sharing responsibilities.', 'https://www.mindtools.com/pages/main/newMN_TMM.htm', 'MindTools', 'beginner'),
    'Verification': ('Stanford Civic Online Reasoning', 'Practical techniques for fact-checking and verifying claims.', 'https://cor.stanford.edu/', 'Stanford History Education Group', 'beginner'),
}

RESOURCE_BY_SKILL_CI = {key.casefold(): value for key, value in RESOURCE_BY_SKILL.items()}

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
    """Return skill-matched resources for the career and selected course."""
    skills = (career or {}).get('skills', [])
    records = []
    course_key = (career['id'], (selected_course or {}).get('id')) if career else None
    for skill, title, description, url, provider, level, verification in COURSE_RESOURCES.get(course_key, []):
        records.append({
            'id': f"course:{career['id']}:{selected_course['id']}:{skill.casefold().replace(' ', '-')}",
            'title': title,
            'description': description,
            'career_id': career['id'],
            'course_id': selected_course['id'],
            'skill': skill,
            'education_stage': (profile or {}).get('education') or '10th completed',
            'learning_level': level,
            'resource_type': 'learning material',
            'provider': provider,
            'url': url,
            'source_type': 'provider',
            'verification_status': verification,
            'last_verified': '2026-10-29' if verification == 'url_and_provider_checked' else None,
            'recommendation_scope': 'course_specific',
            'access_type': 'unknown',
        })
    for skill in skills:
        source = RESOURCE_BY_SKILL.get(skill) or RESOURCE_BY_SKILL_CI.get(str(skill).casefold())
        if not source:
            continue
        title, description, url, provider, level, *verification = source
        verification_status = verification[0] if verification else 'requires_verification'
        records.append({
            'id': f"{career['id']}:{skill.casefold().replace(' ', '-')}",
            'title': title,
            'description': description,
            'career_id': career['id'],
            'course_id': (selected_course or {}).get('id'),
            'skill': skill,
            'education_stage': (profile or {}).get('education') or '10th completed',
            'learning_level': level,
            'resource_type': 'learning material',
            'provider': provider,
            'url': url,
            'source_type': 'provider',
            'verification_status': verification_status,
            'last_verified': '2026-10-29' if verification else None,
            'recommendation_scope': 'career_level',
            'access_type': 'unknown',
        })
    return records


def coverage_matrix(career_records, course_records, pathway_lookup):
    rows = []
    for career in career_records:
        related = [item for item in course_records if career['id'] in item['career_ids']]
        skills = pathway_lookup[career['id']]['skills']
        career_with_skills = {**career, 'skills': skills}
        career_level = resources_for(career_with_skills, None, {})
        course_specific = sum(
            len([item for item in resources_for(career_with_skills, course, {}) if item['recommendation_scope'] == 'course_specific'])
            for course in related
        )
        missing_skills = [
            skill for skill in skills
            if skill not in RESOURCE_BY_SKILL and str(skill).casefold() not in RESOURCE_BY_SKILL_CI
        ]
        rows.append({
            'career_id': career['id'],
            'career_name': career['name'],
            'course_ids': [item['id'] for item in related],
            'course_names': [item['name'] for item in related],
            'course_specific_resources': course_specific,
            'career_level_resources': len(career_level),
            'verified_resource_urls': sum(item['verification_status'] != 'requires_verification' for item in career_level),
            'unverified_resources': sum(item['verification_status'] == 'requires_verification' for item in career_level),
            'missing_skill_mappings': missing_skills,
            'missing_course_mappings': [item['id'] for item in related if not COURSE_RESOURCES.get((career['id'], item['id']))],
            'coverage_status': 'covered' if career_level else 'no_curated_resources',
        })
    return rows
