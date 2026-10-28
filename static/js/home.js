if ($('#homeCategories')) {
  (async () => {
    try {
      const careers = await api('/api/careers');
      const categories = [...new Set(careers.map(career => career.category))].sort();
      const categoryRoot = $('#homeCategories');
      const preview = $('#homeCareers');
      const draw = category => {
        const chosen = careers.filter(career => !category || career.category === category).slice(0, 3);
        preview.innerHTML = chosen.map(career => `<article class="card career-card"><span class="pill">${esc(career.category)}</span><h3>${esc(career.name)}</h3><p>${esc(career.day_to_day || career.description)}</p><div class="card-foot"><button class="button" type="button" data-career="${esc(career.id)}">Explore pathway</button></div></article>`).join('');
        preview.querySelectorAll('[data-career]').forEach(button => button.addEventListener('click', () => choose(button.dataset.career)));
        $('#categoryExplore').href = category ? `/careers?category=${encodeURIComponent(category)}` : '/careers';
      };
      categoryRoot.innerHTML = categories.slice(0, 8).map(category => `<button class="category-card" type="button" aria-pressed="false" data-category="${esc(category)}">${esc(category)}<small>Explore careers in this area</small></button>`).join('');
      categoryRoot.querySelectorAll('[data-category]').forEach(button => button.addEventListener('click', () => {
        const active = button.getAttribute('aria-pressed') === 'true';
        categoryRoot.querySelectorAll('[data-category]').forEach(item => item.setAttribute('aria-pressed', 'false'));
        if (!active) button.setAttribute('aria-pressed', 'true');
        draw(active ? '' : button.dataset.category);
      }));
      draw('');
    } catch (error) {
      $('#homeCategories').innerHTML = '<p class="notice">Career categories could not load. Try opening the career library.</p>';
      $('#homeCareers').innerHTML = '<a class="button" href="/careers">Open career library</a>';
    }
  })();
}
