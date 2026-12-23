/* Shared chapter navigation: section tracking, active links, mobile menu. */
document.addEventListener('DOMContentLoaded', () => {
  const sidebar = document.querySelector('.sidebar');
  const toggle = document.getElementById('menu-toggle');
  toggle?.setAttribute('aria-expanded', 'false');
  toggle?.addEventListener('click', () => {
    const open = sidebar?.classList.toggle('open') ?? false;
    toggle.setAttribute('aria-expanded', String(open));
  });

  // Chapter 1 puts the anchor on <section>; chapter 2 puts it on <h2>.
  // Support both, and assign IDs to any previously unnumbered headings.
  const headings = [...document.querySelectorAll('main article h2, main article h3')];
  const sections = headings.map((heading, index) => {
    const anchor = heading.id ? heading : heading.closest('section[id]') || heading;
    if (!anchor.id) anchor.id = `chapter-section-${index + 1}`;
    return {heading, anchor, id: anchor.id};
  });

  // Generate the right-hand on-page TOC for BOTH chapters.
  const rightnav = document.querySelector('.rightnav');
  if (rightnav && sections.length) {
    rightnav.querySelectorAll('a').forEach(a => a.remove());
    sections.forEach(({heading, id}) => {
      const a = document.createElement('a');
      a.href = '#' + id;
      a.textContent = heading.textContent.trim();
      if (heading.tagName === 'H3') a.classList.add('toc-level-3');
      rightnav.appendChild(a);
    });
  }

  const tocLinks = [...document.querySelectorAll('.sidebar a[href], .rightnav a[href]')]
    .filter(a => a.getAttribute('href')?.startsWith('#'));
  let lastActive = null;
  const update = () => {
    if (!sections.length) return;
    let active = sections[0].id;
    const threshold = 135;
    for (const item of sections) {
      if (item.anchor.getBoundingClientRect().top <= threshold) active = item.id;
    }
    // Near page bottom the last heading should be selected.
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 8) {
      active = sections[sections.length - 1].id;
    }
    if (lastActive === active) return;
    lastActive = active;
    for (const link of tocLinks) {
      const selected = link.getAttribute('href') === '#' + active;
      link.classList.toggle('active', selected);
      if (selected) {
        link.setAttribute('aria-current', 'location');
        const parent = link.closest('details');
        if (parent) parent.open = true;
        if (link.closest('.sidebar')) link.scrollIntoView({block:'nearest', inline:'nearest'});
      } else {
        link.removeAttribute('aria-current');
      }
    }
  };
  let pending = false;
  window.addEventListener('scroll', () => {
    if (!pending) {
      pending = true;
      requestAnimationFrame(() => { pending = false; update(); });
    }
  }, {passive:true});
  window.addEventListener('hashchange', update);
  document.querySelectorAll('.sidebar a[href^="#"]').forEach(a => {
    a.addEventListener('click', () => {
      sidebar?.classList.remove('open');
      toggle?.setAttribute('aria-expanded','false');
      setTimeout(update, 120);
    });
  });
  update();
});
