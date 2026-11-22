(() => {
  const body = document.getElementById('body');
  const tree = document.getElementById('tree');
  if (!body || !tree) return;

  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const headings = [...body.querySelectorAll('h2, h3')];
  const bar = document.getElementById('prog');
  const topBar = document.getElementById('topProg');
  const title = document.getElementById('h1');
  const railTitle = document.getElementById('railTitle');
  const BAR_WIDTH = 28;

  tree.innerHTML = headings.map((h, i) =>
    `<a href="#${h.id}" data-i="${i}" class="${h.tagName === 'H3' ? 'sub' : ''}"><span class="br">└</span>${h.textContent}</a>`
  ).join('');
  const links = [...tree.querySelectorAll('a')];

  links.forEach((link) => link.addEventListener('click', (event) => {
    event.preventDefault();
    const target = headings[Number(link.dataset.i)];
    target.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'start' });
    history.pushState(null, '', '#' + target.id);
  }));

  function update() {
    const articleEnd = body.getBoundingClientRect().bottom + scrollY - innerHeight;
    const pageEnd = document.documentElement.scrollHeight - innerHeight;
    const max = Math.max(1, Math.min(articleEnd, pageEnd));
    const t = Math.max(0, Math.min(1, scrollY / max));
    const filled = Math.round(BAR_WIDTH * t);
    bar.innerHTML = `<b>${'▓'.repeat(filled)}</b>${'░'.repeat(BAR_WIDTH - filled)} ${String(Math.round(t * 100)).padStart(2, '0')}%`;
    topBar.style.width = `${t * 100}%`;

    let current = 0;
    headings.forEach((h, i) => { if (h.getBoundingClientRect().top < innerHeight * 0.4) current = i; });
    links.forEach((link, i) => link.classList.toggle('on', i === current));
    railTitle.classList.toggle('on', title.getBoundingClientRect().bottom < 0);
  }

  addEventListener('scroll', update, { passive: true });
  addEventListener('resize', update);
  update();

  if (location.hash) {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target) setTimeout(() => target.scrollIntoView(), 100);
  }
})();
