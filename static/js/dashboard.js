const roadmapKey = () => `progress:${selected()}:${store.get('route', 0)}`;
const skillsKey = () => `skills:${selected()}`;
const statusLabel = status => ({
  in_progress: 'In progress',
  completed: 'Completed',
  upcoming: 'Upcoming',
  locked: 'Locked',
  not_applicable: 'Not applicable'
}[status] || status);

(async () => {
  const root = $('#roadItems') || $('#dashboard');
  if (!root) return;

  async function loadRoadmap() {
    const profile = store.get('profile', {});
    const payload = {
      career_id: selected(),
      course_id: selectedCourse(),
      route_index: store.get('route', 0),
      profile,
      statuses: store.get(roadmapKey(), [])
    };
    const roadmap = await api('/api/roadmap', payload);

    if ($('#roadItems')) {
      renderRoadmapView(roadmap);
    } else {
      renderDashboardView(roadmap);
    }
  }

  function renderRoadmapView(roadmap) {
    let items = roadmap.stages || [];
    let summary = roadmap.summary;
    const careerId = roadmap.career.id;
    const routes = roadmap.routes || [];
    const activeRoute = roadmap.route_index || 0;

    $('#roadTitle').textContent = `${roadmap.career.name} roadmap`;

    function updateSummaryUI() {
      const applicable = items.filter(i => i.status !== 'not_applicable');
      const completed = applicable.filter(i => i.status === 'completed').length;
      const inProgress = applicable.filter(i => i.status === 'in_progress').length;
      const upcoming = applicable.filter(i => i.status === 'upcoming').length;
      const locked = applicable.filter(i => i.status === 'locked').length;
      const percent = applicable.length ? Math.round((100 * completed) / applicable.length) : 0;

      $('#roadSummary').textContent = `${completed} completed · ${inProgress} in progress · ${upcoming} upcoming · ${locked} locked`;
      $('#roadBar').style.width = `${percent}%`;
      $('#roadCount').textContent = `${percent}% complete`;
    }

    function saveStageStatus(index, value, stepEl) {
      items[index].status = value;
      const next = items.map(item => item.status);
      store.set(roadmapKey(), next);
      if (stepEl) {
        stepEl.dataset.status = value;
        const pill = stepEl.querySelector('.status-pill');
        if (pill) {
          pill.className = `pill status-pill status-pill--${value}`;
          pill.textContent = statusLabel(value);
        }
      }
      updateSummaryUI();
    }

    const savedSkills = new Set(store.get(skillsKey(), []));
    const skillsList = roadmap.skills || [];

    const contextHtml = `
      <div class="card roadmap-context">
        <div class="roadmap-context-main">
          <div>
            <span class="eyebrow">${esc(roadmap.career.category || 'Career roadmap')}</span>
            <h3>${esc(roadmap.career.name)} · ${esc(roadmap.route_name || 'Main route')}</h3>
            <p>${roadmap.selected_course
              ? `Selected course: <strong>${esc(roadmap.selected_course.name)}</strong>`
              : 'No course selected yet — choose a course on the pathway page to tailor stage 3.'}</p>
          </div>
          <div class="roadmap-links">
            <a class="button secondary" href="/career-details?id=${encodeURIComponent(careerId)}">Career details</a>
            <a class="button secondary" href="/pathway">Education pathway</a>
            <a class="button secondary" href="/resources">Learning resources</a>
          </div>
        </div>
        ${routes.length > 1 ? `
          <div class="roadmap-route-bar">
            <span>Switch route:</span>
            <div class="roadmap-route-pills">
              ${routes.map(r => `<button type="button" class="choice${r.index === activeRoute ? ' active' : ''}" data-road-route="${r.index}">${esc(r.name)}</button>`).join('')}
            </div>
          </div>` : ''}
      </div>`;

    const stagesHtml = `
      <div class="roadmap-timeline">
        ${items.map((item, idx) => `
          <article class="card road-step" data-status="${esc(item.status)}">
            <div class="road-step-marker" aria-hidden="true">${idx + 1}</div>
            <div class="road-step-body">
              <div class="road-step-head">
                <div>
                  <span class="pill status-pill status-pill--${esc(item.status)}">${esc(statusLabel(item.status))}</span>
                  <h3>${esc(item.title)}</h3>
                </div>
                <div class="road-step-control">
                  ${item.education_stage
                    ? `<a class="button secondary" href="/profile">Update profile</a>`
                    : item.status === 'locked'
                      ? `<a class="button secondary" href="/profile">View prerequisite</a>`
                      : `<select class="input status" data-index="${item.index}" aria-label="Status for ${esc(item.title)}">
                          <option value="upcoming" ${item.status === 'upcoming' ? 'selected' : ''}>Upcoming</option>
                          <option value="in_progress" ${item.status === 'in_progress' ? 'selected' : ''}>In progress</option>
                          <option value="completed" ${item.status === 'completed' ? 'selected' : ''}>Completed</option>
                        </select>`}
                </div>
              </div>
              <p>${esc(item.detail)}</p>
              ${item.alternatives ? `<p class="road-alt"><b>Another possibility:</b> ${esc(item.alternatives)}</p>` : ''}
              ${item.locked_reason ? `<p class="notice">${esc(item.locked_reason)}</p>` : ''}
            </div>
          </article>`).join('')}
      </div>`;

    const skillsHtml = skillsList.length ? `
      <div class="card roadmap-skills">
        <div class="roadmap-skills-head">
          <div>
            <span class="eyebrow">Skill tracker</span>
            <h3>Key skills to practise for ${esc(roadmap.career.name)}</h3>
            <p>Check off skills as you build hands-on confidence. Saved in this browser.</p>
          </div>
          <span class="progress-count" id="skillsCount">${savedSkills.size} / ${skillsList.length} practised</span>
        </div>
        <div class="skills-check-grid">
          ${skillsList.map(skill => `
            <label class="skill-check${savedSkills.has(skill) ? ' is-checked' : ''}">
              <input type="checkbox" data-skill="${esc(skill)}" ${savedSkills.has(skill) ? 'checked' : ''}>
              <span>${esc(skill)}</span>
            </label>`).join('')}
        </div>
        ${roadmap.exams || roadmap.preparation ? `
          <div class="roadmap-extra">
            ${roadmap.exams ? `<div><b>Key exams:</b> ${esc(roadmap.exams)}</div>` : ''}
            ${roadmap.preparation ? `<div><b>Starter project:</b> ${esc(roadmap.preparation)}</div>` : ''}
          </div>` : ''}
      </div>` : '';

    root.innerHTML = contextHtml + stagesHtml + skillsHtml;
    updateSummaryUI();

    root.querySelectorAll('.status').forEach(control => {
      control.addEventListener('change', () => {
        const idx = Number(control.dataset.index);
        saveStageStatus(idx, control.value, control.closest('.road-step'));
      });
    });

    root.querySelectorAll('[data-road-route]').forEach(btn => {
      btn.addEventListener('click', () => {
        store.set('route', Number(btn.dataset.roadRoute));
        loadRoadmap();
      });
    });

    root.querySelectorAll('[data-skill]').forEach(checkbox => {
      checkbox.addEventListener('change', () => {
        const skill = checkbox.dataset.skill;
        if (checkbox.checked) savedSkills.add(skill);
        else savedSkills.delete(skill);
        store.set(skillsKey(), [...savedSkills]);
        checkbox.closest('.skill-check')?.classList.toggle('is-checked', checkbox.checked);
        const countEl = $('#skillsCount');
        if (countEl) countEl.textContent = `${savedSkills.size} / ${skillsList.length} practised`;
      });
    });
  }

  function renderDashboardView(roadmap) {
    const items = roadmap.stages || [];
    const summary = roadmap.summary;
    const next = items.find(item => item.status === 'in_progress') || items.find(item => item.status === 'upcoming') || items[0];
    root.innerHTML = `<div class="grid three">
      <article class="card">
        <span class="pill">Selected career</span>
        <h3>${esc(roadmap.career.name)}</h3>
        <p>${roadmap.selected_course ? `Selected course: ${esc(roadmap.selected_course.name)}` : 'Choose a course to tailor your pathway.'}</p>
        <div class="actions">
          <a class="button secondary" href="/pathway">View pathway</a>
          <a class="button secondary" href="/career-details?id=${encodeURIComponent(roadmap.career.id)}">Details</a>
        </div>
      </article>
      <article class="card">
        <span class="pill">Progress</span>
        <h3>${summary.percent}% complete</h3>
        <p>${summary.completed} of ${summary.total} applicable stages completed (${esc(roadmap.route_name || 'Main route')}).</p>
        <a class="button secondary" href="/roadmap">Update roadmap</a>
      </article>
      <article class="card tips-panel">
        <span class="eyebrow">Next step</span>
        <h3>${esc(next.title)}</h3>
        <p>${esc(next.action)}</p>
        <a class="button secondary" href="/resources">Find resources</a>
      </article>
    </div>`;
  }

  try {
    await loadRoadmap();
  } catch (error) {
    root.innerHTML = '<div class="card empty-state"><h2>Select a career first</h2><p>Start discovery, then select a course to create a tailored roadmap.</p><a class="button" href="/discovery">Start discovery</a></div>';
  }
})();
