(() => {
  const isDetailPage = !!document.querySelector('#detail');
  const isPathwayPage = !!document.querySelector('.pathway-page');
  if (!isDetailPage && !isPathwayPage) return;

  const careerId = selected();
  if (!careerId) return;

  function buildPredefinedQA(c) {
    const name = c.name || 'this career';
    const tags = (c.tags || []).join(', ') || 'problem-solving and curiosity';
    const skillsList = c.skills || [];
    const skillsBullets = skillsList.length
      ? skillsList.map(s => `- **${s}**`).join('\n')
      : '- **Core subject fundamentals**\n- **Problem-solving & communication**';
    const coursesBullets = (c.course_options || []).length
      ? c.course_options.map(opt => `- **${opt.name}**${opt.note ? ` — ${opt.note}` : ''}`).join('\n')
      : '- **Listed degree & diploma options** — Check the course cards on this page.';
    const altRoutesBullets = (c.routes || []).slice(1).length
      ? (c.routes || []).slice(1).map(r => `- **${r.name}**${r.summary ? ` — ${r.summary}` : ''}`).join('\n')
      : '';
    const firstStep = c.starter_actions?.[0] || c.preparation || 'Explore beginner projects and talk to someone in the field.';
    const secondStep = c.starter_actions?.[1] || c.preparation || 'Build a small hands-on project to test your interest.';
    const subjects = (c.matching?.subjects || []).join(', ');
    const activities = (c.matching?.activities || []).join(', ');

    return [
      {
        id: 'daily',
        featured: true,
        keywords: ['do', 'daily', 'day', 'work', 'involve', 'role', 'job', 'responsibility', 'responsibilities', 'what is'],
        q: `What does a ${name} actually do day to day?`,
        a: `Here’s a quick look at life as a **${name}**:\n\n${c.role_description || c.description || `Working on meaningful problems in ${c.category || 'this field'}.`}\n\n- **Day-to-day focus:** ${c.day_to_day || c.overview || 'Solving practical challenges and collaborating with a team.'}\n- **Field:** ${c.category || 'Career'}\n- **Core themes:** ${tags}\n\nIf you enjoy **${tags.split(',')[0].trim()}**, this role gives you plenty of room to grow.`
      },
      {
        id: 'stream-exams',
        featured: true,
        keywords: ['stream', '11th', '12th', 'subject', 'subjects', 'exam', 'exams', 'entrance', 'test', 'eligibility', 'qualify'],
        q: `Which 11th–12th stream and exams do I need for ${name}?`,
        a: `To prepare for **${name}** after 10th, here is the typical academic track:\n\n- **11th–12th & preparation:** ${c.stream || 'Check recommended subject combinations.'}\n- **Entrance & professional exams:** ${c.exams || 'Depends on your chosen course and institution.'}\n\n*Tip: Always double-check the latest official admission and exam notifications before finalizing your stream.*`
      },
      {
        id: 'first-step',
        featured: true,
        keywords: ['start', 'first', 'step', 'begin', 'prepare', 'preparation', 'now', 'today', 'how to become'],
        q: `What is my first practical step to start preparing?`,
        a: `You don’t have to figure everything out at once. Start with these two practical steps for **${name}**:\n\n- **Start here:** ${firstStep}\n- **Follow up with:** ${secondStep}\n\nOnce you’re ready, pick a course option on this page to unlock your step-by-step roadmap.`
      },
      {
        id: 'courses',
        featured: false,
        keywords: ['course', 'courses', 'degree', 'degrees', 'college', 'study', 'btech', 'bsc', 'diploma', 'education'],
        q: `What courses or degrees lead to ${name}?`,
        a: `Here are the main study routes students take for **${name}**:\n\n${coursesBullets}\n\n**How to choose:** ${c.decision_help || 'Compare official course requirements, duration, and curriculum before deciding.'}`
      },
      {
        id: 'skills',
        featured: false,
        keywords: ['skill', 'skills', 'learn', 'ability', 'abilities', 'tool', 'tools', 'practise', 'practice'],
        q: `What skills should I build for ${name}?`,
        a: `Building these core skills early will give you a strong head start in **${name}**:\n\n${skillsBullets}${activities ? `\n\n- **Try these activities:** ${activities}` : ''}`
      },
      {
        id: 'alternative',
        featured: false,
        keywords: ['alternative', 'other', 'without', 'no math', 'no biology', 'different', 'switch', 'route', 'routes', 'option'],
        q: `Are there alternative routes to become a ${name}?`,
        a: altRoutesBullets
          ? `Yes! There’s more than one way to reach **${name}**:\n\n${altRoutesBullets}\n\n- **Quick note:** ${c.preview || 'Update your Profile preferences (such as without Math or Biology) to see flexible routes on the Pathway page.'}`
          : `Yes, you have flexibility depending on your subjects:\n\n- **Pathway note:** ${c.preview || 'Compare the listed course options and update your Profile preferences to view alternative routes on the Pathway page.'}`
      },
      {
        id: 'fit',
        featured: false,
        keywords: ['suit', 'right for me', 'good for', 'enjoy', 'interest', 'interests', 'personality', 'who'],
        q: `How do I know if ${name} is right for me?`,
        a: `**${name}** tends to be a great fit if you’re curious about **${tags}**:\n\n${subjects ? `- **Helpful school subjects:** ${subjects}\n` : ''}${activities ? `- **Activities you might enjoy:** ${activities}\n` : ''}- **Best way to test it:** Try a small beginner project or watch someone’s day-in-the-life workflow before committing.`
      },
      {
        id: 'project',
        featured: false,
        keywords: ['project', 'projects', 'activity', 'activities', 'try', 'hands-on', 'portfolio', 'experience'],
        q: `What beginner project or activity can I try right now?`,
        a: `Here is a hands-on way to explore **${name}** right now:\n\n- **Starter project:** ${c.preparation || firstStep}\n- **Skills you’ll practice:** ${(skillsList.slice(0, 3).join(', ')) || 'core fundamentals'}\n\nEven a small weekend project will tell you a lot about whether you enjoy this path.`
      },
      {
        id: 'roadmap',
        featured: false,
        keywords: ['roadmap', 'plan', 'timeline', 'stage', 'stages', 'next', 'path', 'pathway'],
        q: `How do I turn ${name} into a step-by-step roadmap?`,
        a: `You can turn **${name}** into an actionable plan in three clicks:\n\n- **1. View education pathway:** Click *View education pathway* (or pick a course card) to see each stage.\n- **2. Compare routes:** Switch between main and alternative routes.\n- **3. Track progress:** Open *Start my roadmap* to check off milestones as you complete them.`
      }
    ];
  }

  function renderRichText(text) {
    const lines = esc(text).split('\n');
    let html = '';
    let inList = false;

    const formatInline = s => s
      .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.+?)\*/g, '<em>$1</em>');

    for (const raw of lines) {
      const line = raw.trim();
      if (line.startsWith('- ')) {
        if (!inList) {
          html += '<ul class="assistant-list">';
          inList = true;
        }
        html += `<li>${formatInline(line.slice(2))}</li>`;
      } else {
        if (inList) {
          html += '</ul>';
          inList = false;
        }
        if (line) html += `<p>${formatInline(line)}</p>`;
      }
    }
    if (inList) html += '</ul>';
    return html;
  }

  function matchPredefined(query, qaList) {
    const q = query.trim().toLowerCase();
    if (!q) return null;
    const exact = qaList.find(item => item.q.toLowerCase() === q);
    if (exact) return exact;

    let best = null;
    let bestScore = 0;
    for (const item of qaList) {
      let score = 0;
      for (const kw of item.keywords) {
        if (q.includes(kw)) score += kw.includes(' ') ? 3 : 2;
      }
      if (score > bestScore) {
        bestScore = score;
        best = item;
      }
    }
    return bestScore >= 2 ? best : null;
  }

  async function initAssistant() {
    let career;
    try {
      career = await api(`/api/career/${encodeURIComponent(careerId)}`);
    } catch {
      return;
    }
    if (!career || !career.name) return;

    const qaList = buildPredefinedQA(career);
    const featured = qaList.filter(item => item.featured);
    const more = qaList.filter(item => !item.featured);
    let isGenerating = false;

    const root = document.createElement('div');
    root.className = `role-assistant${isDetailPage ? ' is-pop' : ''}`;
    root.innerHTML = `
      <div class="assistant-panel" id="assistantPanel" role="dialog" aria-label="AI Assistant for ${esc(career.name)}" hidden>
        <div class="assistant-head">
          <div class="assistant-title-wrap">
            <span class="assistant-spark" aria-hidden="true">✦</span>
            <div>
              <strong>Ask AI · ${esc(career.name)}</strong>
              <small>${esc(career.category || 'Career role')} assistant</small>
            </div>
          </div>
          <div class="assistant-head-actions">
            <button type="button" class="assistant-icon-btn" id="assistantReset" title="New chat" aria-label="New chat">↺</button>
            <button type="button" class="assistant-icon-btn" id="assistantClose" title="Close assistant" aria-label="Close assistant">✕</button>
          </div>
        </div>

        <div class="assistant-body" id="assistantBody">
          <div class="assistant-welcome">
            <p class="assistant-intro">Hi! Ask me anything about becoming a <b>${esc(career.name)}</b>, or tap a question below:</p>
            <div class="assistant-featured" id="assistantFeatured">
              ${featured.map(item => `<button type="button" class="assistant-q-btn" data-qid="${esc(item.id)}"><span aria-hidden="true">✦</span><span>${esc(item.q)}</span></button>`).join('')}
            </div>
            <details class="assistant-more">
              <summary>More questions (${more.length})</summary>
              <div class="assistant-more-list">
                ${more.map(item => `<button type="button" class="assistant-q-chip" data-qid="${esc(item.id)}">${esc(item.q)}</button>`).join('')}
              </div>
            </details>
          </div>
          <div class="assistant-thread" id="assistantThread" aria-live="polite"></div>
        </div>

        <form class="assistant-form" id="assistantForm">
          <div class="assistant-hint">Hint: Ask like a human — e.g. <em>"What does a ${esc(career.name)} do daily?"</em> or <em>"Which exams after 12th?"</em></div>
          <div class="assistant-input-row">
            <label class="sr-only" for="assistantInput">Ask a question about ${esc(career.name)}</label>
            <input id="assistantInput" class="assistant-input" type="text" maxlength="400" placeholder='Try: "What does a ${esc(career.name)} do daily?"' autocomplete="off">
            <button type="submit" class="assistant-send" id="assistantSend" aria-label="Send question">↑</button>
          </div>
        </form>
      </div>

      <button type="button" class="assistant-fab" id="assistantFab" aria-expanded="false" aria-controls="assistantPanel">
        <span class="assistant-spark" aria-hidden="true">✦</span>
        <span class="assistant-fab-text">Ask AI <small>· ${esc(career.name)}</small></span>
      </button>
    `;

    document.body.append(root);

    const panel = $('#assistantPanel');
    const fab = $('#assistantFab');
    const closeBtn = $('#assistantClose');
    const resetBtn = $('#assistantReset');
    const thread = $('#assistantThread');
    const bodyEl = $('#assistantBody');
    const form = $('#assistantForm');
    const input = $('#assistantInput');
    const sendBtn = $('#assistantSend');

    function togglePanel(open) {
      const shouldOpen = open !== undefined ? open : panel.hidden;
      panel.hidden = !shouldOpen;
      fab.setAttribute('aria-expanded', String(shouldOpen));
      if (shouldOpen) input.focus();
    }

    function appendUserMessage(text) {
      const msg = document.createElement('div');
      msg.className = 'assistant-msg assistant-msg-user';
      msg.innerHTML = `<div class="assistant-bubble">${esc(text)}</div>`;
      thread.append(msg);
      bodyEl.scrollTop = bodyEl.scrollHeight;
    }

    function pickFollowUps(excludeId) {
      return qaList.filter(item => item.id !== excludeId).slice(0, 2);
    }

    function streamBotAnswer(fullText, followUps = []) {
      return new Promise(resolve => {
        isGenerating = true;
        sendBtn.disabled = true;

        const msg = document.createElement('div');
        msg.className = 'assistant-msg assistant-msg-bot';
        const bubble = document.createElement('div');
        bubble.className = 'assistant-bubble';
        bubble.innerHTML = `<div class="assistant-thinking"><span></span><span></span><span></span></div>`;
        msg.append(bubble);
        thread.append(msg);
        bodyEl.scrollTop = bodyEl.scrollHeight;

        setTimeout(() => {
          const tokens = fullText.split(/(\s+)/);
          let idx = 0;
          let current = '';

          const timer = setInterval(() => {
            const step = Math.min(idx + 3, tokens.length);
            current += tokens.slice(idx, step).join('');
            idx = step;
            bubble.innerHTML = `${renderRichText(current)}<span class="assistant-cursor" aria-hidden="true"></span>`;
            bodyEl.scrollTop = bodyEl.scrollHeight;

            if (idx >= tokens.length) {
              clearInterval(timer);
              bubble.innerHTML = `${renderRichText(fullText)}<span class="assistant-meta">✦ Skill Bridge AI</span>`;
              if (followUps.length) {
                const chips = document.createElement('div');
                chips.className = 'assistant-followups';
                chips.innerHTML = followUps.map(f => `<button type="button" class="assistant-q-chip" data-qid="${esc(f.id)}">${esc(f.q)}</button>`).join('');
                chips.querySelectorAll('[data-qid]').forEach(btn => btn.addEventListener('click', () => handlePredefined(btn.dataset.qid)));
                msg.append(chips);
              }
              bodyEl.scrollTop = bodyEl.scrollHeight;
              isGenerating = false;
              sendBtn.disabled = false;
              resolve();
            }
          }, 28);
        }, 480);
      });
    }

    async function handlePredefined(qid) {
      if (isGenerating) return;
      const item = qaList.find(q => q.id === qid);
      if (!item) return;
      appendUserMessage(item.q);
      await streamBotAnswer(item.a, pickFollowUps(item.id));
    }

    async function handleUserQuestion(rawText) {
      if (isGenerating) return;
      const text = rawText.trim();
      if (!text) return;
      input.value = '';
      appendUserMessage(text);

      const matched = matchPredefined(text, qaList);
      if (matched) {
        await streamBotAnswer(matched.a, pickFollowUps(matched.id));
        return;
      }

      isGenerating = true;
      sendBtn.disabled = true;
      const msg = document.createElement('div');
      msg.className = 'assistant-msg assistant-msg-bot';
      const bubble = document.createElement('div');
      bubble.className = 'assistant-bubble';
      bubble.innerHTML = `<div class="assistant-thinking"><span></span><span></span><span></span></div>`;
      msg.append(bubble);
      thread.append(msg);
      bodyEl.scrollTop = bodyEl.scrollHeight;

      try {
        const res = await api('/api/career/guidance', {
          career_id: career.id,
          course_id: selectedCourse(),
          profile: store.get('profile', {}),
          question: text
        });
        msg.remove();
        await streamBotAnswer(res.text, featured.slice(0, 2));
      } catch {
        msg.remove();
        await streamBotAnswer(
          `I couldn’t reach the server right now, but you can tap any of the questions above to explore **${career.name}**!`,
          featured.slice(0, 2)
        );
      }
    }

    fab.addEventListener('click', () => togglePanel());
    closeBtn.addEventListener('click', () => togglePanel(false));
    resetBtn.addEventListener('click', () => {
      if (isGenerating) return;
      thread.innerHTML = '';
      bodyEl.scrollTop = 0;
      input.focus();
    });

    root.querySelectorAll('[data-qid]').forEach(btn => {
      btn.addEventListener('click', () => handlePredefined(btn.dataset.qid));
    });

    form.addEventListener('submit', e => {
      e.preventDefault();
      handleUserQuestion(input.value);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAssistant);
  else initAssistant();
})();
