(async () => {
  try {
    const p = await api('/api/pathway', {
      career_id: selected(),
      course_id: selectedCourse(),
      profile: store.get('profile', {})
    });
    document.title = `${p.career.name} pathway | Skill Bridge-AI`;
    $('#title').textContent = `${p.career.name} pathway`;
    $('#note').textContent = p.personal_note;

    const currentCourseId = selectedCourse();
    $('#courses').innerHTML = (p.course_options || []).map((course, idx) => {
      const isSelected = course.id === currentCourseId;
      return `<article class="course-choice${isSelected ? ' is-selected' : ''}">
        <div class="course-choice-top">
          <span class="course-choice-num">Course ${String(idx + 1).padStart(2, '0')}</span>
          ${isSelected ? '<span class="pill status-pill status-pill--completed">Selected ✓</span>' : ''}
        </div>
        <h3>${esc(course.name)}</h3>
        <p>${esc(course.note)}</p>
        <p class="notice">Information requires official verification.</p>
        <button class="button ${isSelected ? '' : 'secondary'}" type="button" data-course="${esc(course.id)}">${isSelected ? 'Selected course ✓' : 'Select this course'}</button>
      </article>`;
    }).join('');

    document.querySelectorAll('[data-course]').forEach(button => {
      button.onclick = () => chooseCourse(p.career.id, button.dataset.course);
    });

    const actionsBox = document.querySelector('.pathway-actions .actions');
    if (actionsBox && !actionsBox.querySelector('[data-details-link]')) {
      actionsBox.insertAdjacentHTML(
        'beforeend',
        `<a class="button secondary" data-details-link href="/career-details?id=${encodeURIComponent(p.career.id)}">Career details</a>`
      );
    }

    /* Add Expand/Collapse all button to timeline heading */
    const timelineHeading = document.querySelector('.pathway-main > .section-heading');
    if (timelineHeading && !timelineHeading.querySelector('#toggleAllStages')) {
      timelineHeading.insertAdjacentHTML(
        'beforeend',
        '<button type="button" class="button secondary pathway-expand-btn" id="toggleAllStages">Expand all</button>'
      );
    }

    /* Insert Pathway Essentials (Stream, Exams, Skills, Starter Actions & Official Sources) before Course choices */
    const courseSection = document.querySelector('.course-section');
    if (courseSection && !document.querySelector('.pathway-essentials')) {
      const guidance = p.course_guidance || {};
      const sources = guidance.sources || [];
      const starterActions = p.starter_actions || [];
      const skills = p.skills || [];

      const essentialsHtml = `
        <div class="pathway-essentials">
          <div class="section-heading">
            <span class="eyebrow">Pathway details</span>
            <h2>Stream, exams &amp; preparation</h2>
            <p>${esc(p.decision_help || 'Use these details to compare subjects, entrance exams, and hands-on skills.')}</p>
          </div>
          <div class="grid two">
            <article class="card">
              <span class="pill">Academic &amp; exams</span>
              <h3>11th–12th stream &amp; degree track</h3>
              <p><strong>Recommended stream:</strong> ${esc(p.stream || 'Compare subject combinations after 10th.')}</p>
              <p><strong>Degree / study track:</strong> ${esc(p.degree || 'Explore the course options below.')}</p>
              <p><strong>Key exams:</strong> ${esc(p.exams || 'Depends on the institution and course.')}</p>
              ${guidance.eligibility?.summary ? `<div class="notice"><strong>Course eligibility note:</strong> ${esc(guidance.eligibility.summary)}</div>` : ''}
              ${sources.length ? `
                <div class="pathway-sources">
                  <strong>Official reference sources:</strong>
                  <ul>
                    ${sources.map(src => `<li><a href="${esc(src.url)}" target="_blank" rel="noopener noreferrer">${esc(src.title)}</a> <small>(${esc(src.organization)}${src.checked_on ? ` · checked ${esc(src.checked_on)}` : ''})</small></li>`).join('')}
                  </ul>
                </div>` : ''}
            </article>
            <article class="card">
              <span class="pill">Skills &amp; starter plan</span>
              <h3>What to practise early</h3>
              ${skills.length ? `<div class="chips pathway-chips">${skills.map(s => `<span>${esc(s)}</span>`).join('')}</div>` : ''}
              ${p.preparation ? `<p><strong>Starter project:</strong> ${esc(p.preparation)}</p>` : ''}
              ${starterActions.length ? `
                <div class="pathway-starter">
                  <strong>First practical steps:</strong>
                  <ol>
                    ${starterActions.map(step => `<li>${esc(step)}</li>`).join('')}
                  </ol>
                </div>` : ''}
              <div class="actions" style="margin-bottom:0">
                <a class="button secondary" href="/resources">Find learning resources</a>
              </div>
            </article>
          </div>
        </div>`;
      courseSection.insertAdjacentHTML('beforebegin', essentialsHtml);
    }

    let route = store.get('route', 0);
    let allExpanded = false;

    function draw() {
      route = Math.max(0, Math.min(Number(route) || 0, p.routes.length - 1));
      store.set('route', route);
      const active = p.routes[route];
      const stages = active.stages || [];
      const activeCourseLabel = p.selected_course ? p.selected_course.name : 'Not selected yet';

      $('#routeButtons').innerHTML = p.routes.map((item, index) =>
        `<button class="button" aria-pressed="${index === route}" data-route="${index}" type="button">${esc(item.name)}</button>`
      ).join('');
      $('#routeName').textContent = active.name;
      $('#routeDescription').textContent = active.summary || `A route for ${p.career.name}. Review the milestones in order, then open your roadmap to track progress.`;
      $('#routeStats').innerHTML = `
        <div class="route-stat"><b>${stages.length}</b><span><strong>Milestones</strong>to explore</span></div>
        <div class="route-stat"><b>${(p.skills || []).length}</b><span><strong>Useful skills</strong>to practise</span></div>
        <div class="route-stat"><b>↗</b><span><strong>Selected course</strong>${esc(activeCourseLabel)}</span></div>
        <div class="pathway-sidebar-details">
          <div><b>Stream</b><span>${esc(p.stream || 'Flexible')}</span></div>
          <div><b>Exams</b><span>${esc(p.exams || 'Varies by course')}</span></div>
          <div class="pathway-sidebar-actions">
            <a class="button" href="/roadmap">Open my roadmap</a>
            <a class="button secondary" href="/career-details?id=${encodeURIComponent(p.career.id)}">Career details</a>
          </div>
        </div>`;

      $('#timeline').innerHTML = stages.map((stage, index) => `
        <details class="pathway-stage" ${index < 2 ? 'open' : ''}>
          <summary data-step="STEP ${index + 1}">
            <span class="stage-marker">${index + 1}</span>
            <span class="stage-title">${esc(stage.title)}</span>
          </summary>
          <div class="stage-details">
            <p>${esc(stage.detail)}</p>
            ${stage.alternatives ? `<p class="stage-alt"><b>Another possibility:</b> ${esc(stage.alternatives)}</p>` : ''}
          </div>
        </details>`).join('');

      allExpanded = false;
      const toggleBtn = $('#toggleAllStages');
      if (toggleBtn) {
        toggleBtn.textContent = 'Expand all';
        toggleBtn.onclick = () => {
          allExpanded = !allExpanded;
          document.querySelectorAll('#timeline .pathway-stage').forEach(el => {
            el.open = allExpanded;
          });
          toggleBtn.textContent = allExpanded ? 'Collapse all' : 'Expand all';
        };
      }

      document.querySelectorAll('[data-route]').forEach(button => {
        button.onclick = () => {
          route = Number(button.dataset.route);
          store.set('route', route);
          draw();
          $('#timeline').scrollIntoView({ behavior: 'smooth', block: 'start' });
        };
      });
    }
    draw();
  } catch (error) {
    $('#note').textContent = 'Select a career to see a route that you can explore.';
    $('#routeButtons').innerHTML = '<a class="button" href="/careers">Explore careers</a>';
  }
})();
