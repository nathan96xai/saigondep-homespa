/* Saigondep HomeSpa — tương tác giao diện */
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---- Header thu gọn khi cuộn + nút lên đầu trang ---- */
  const header = $('#header');
  const toTop = $('[data-to-top]');
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle('scrolled', y > 40);
    toTop && toTop.classList.toggle('show', y > 600);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  toTop && toTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));

  /* ---- Menu trên điện thoại ---- */
  const nav = $('#nav');
  const overlay = $('.nav-overlay');
  const openBtn = $('[data-nav-open]');
  const setNav = (open) => {
    nav.classList.toggle('open', open);
    overlay && overlay.classList.toggle('show', open);
    openBtn && openBtn.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
    document.body.classList.toggle('nav-open', open);
  };
  openBtn && openBtn.addEventListener('click', () => setNav(true));
  $$('[data-nav-close]').forEach((b) => b.addEventListener('click', () => setNav(false)));
  $$('.nav li').forEach((li) => {
    const dd = $('.dropdown', li);
    if (!dd) return;
    $('a', li).addEventListener('click', (e) => {
      if (window.innerWidth <= 1024 && !li.classList.contains('open')) {
        e.preventDefault();
        li.classList.add('open');
      }
    });
  });
  $$('.nav a[href*="#"]').forEach((a) => a.addEventListener('click', () => setNav(false)));

  /* ---- Tìm kiếm ---- */
  const search = $('#search');
  $('[data-search-open]')?.addEventListener('click', () => { search.classList.add('open'); $('input', search).focus(); });
  $('[data-search-close]')?.addEventListener('click', () => search.classList.remove('open'));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { search?.classList.remove('open'); nav && setNav(false); }
  });

  /* ---- Slider trang chủ ---- */
  const hero = $('[data-slider]');
  if (hero) {
    const slides = $$('.slide', hero);
    const dots = $$('.hero-dots button', hero);
    let i = 0, timer;
    const go = (n) => {
      slides[i].classList.remove('active'); dots[i]?.classList.remove('active');
      i = (n + slides.length) % slides.length;
      slides[i].classList.add('active'); dots[i]?.classList.add('active');
      dots.forEach((d, k) => d.setAttribute('aria-selected', k === i));
    };
    const play = () => { clearInterval(timer); timer = setInterval(() => go(i + 1), 6500); };
    dots.forEach((d, k) => d.addEventListener('click', () => { go(k); play(); }));
    $('[data-prev]', hero)?.addEventListener('click', () => { go(i - 1); play(); });
    $('[data-next]', hero)?.addEventListener('click', () => { go(i + 1); play(); });
    let sx = 0;
    hero.addEventListener('touchstart', (e) => (sx = e.touches[0].clientX), { passive: true });
    hero.addEventListener('touchend', (e) => {
      const dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) { go(i + (dx < 0 ? 1 : -1)); play(); }
    });
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) play();
  }

  /* ---- Hiệu ứng xuất hiện khi cuộn ---- */
  const io = 'IntersectionObserver' in window ? new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      en.target.classList.add('in');
      io.unobserve(en.target);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;
  $$('.reveal').forEach((el) => (io ? io.observe(el) : el.classList.add('in')));

  /* ---- Đếm số ---- */
  const counters = $$('[data-count]');
  if (counters.length && 'IntersectionObserver' in window) {
    const co = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        const el = en.target, end = +el.dataset.count, t0 = performance.now(), dur = 1600;
        const tick = (t) => {
          const p = Math.min((t - t0) / dur, 1);
          el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))).toLocaleString('vi-VN');
          if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
        co.unobserve(el);
      });
    }, { threshold: 0.6 });
    counters.forEach((c) => co.observe(c));
  }

  /* ---- Lọc dự án ---- */
  $$('[data-filter-group]').forEach((group) => {
    const target = $(group.dataset.filterGroup);
    $$('button', group).forEach((btn) => btn.addEventListener('click', () => {
      $$('button', group).forEach((b) => b.classList.toggle('active', b === btn));
      const f = btn.dataset.filter;
      $$('[data-cat]', target).forEach((it) => {
        it.hidden = !(f === 'all' || it.dataset.cat.split(' ').includes(f));
      });
    }));
  });

  /* ---- Tab nhóm sản phẩm: đánh dấu nhóm đang xem ---- */
  const tabs = $$('.tabs-nav a');
  if (tabs.length && 'IntersectionObserver' in window) {
    const to = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        tabs.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === '#' + en.target.id));
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    $$('.group').forEach((g) => to.observe(g));
  }

  /* ---- Lọc sản phẩm theo từ khóa (?q=) ---- */
  const q = new URLSearchParams(location.search).get('q');
  if (q && $('.group')) {
    // So khớp không dấu: "xong hoi" vẫn tìm ra "xông hơi"
    const norm = (t) => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
    const kw = norm(q.trim());
    document.body.classList.add('searching');
    $$('.group .card').forEach((c) => { c.hidden = !norm(c.textContent).includes(kw); });
    $$('.group').forEach((g) => { g.hidden = !$$('.card', g).some((c) => !c.hidden); });
    const note = $('[data-search-note]');
    if (note) { note.hidden = false; note.querySelector('b').textContent = q; }
  }

  /* ---- Menu Sản phẩm lớn: rê chuột vào danh mục để xem nhóm con ---- */
  $$('.mega').forEach((m) => {
    const tabs = $$('[data-mega-tab]', m);
    const panes = $$('[data-mega-pane]', m);
    const show = (t) => {
      tabs.forEach((x) => x.classList.toggle('active', x === t));
      panes.forEach((p) => p.classList.toggle('active', p.dataset.megaPane === t.dataset.megaTab));
    };
    tabs.forEach((t) => { t.addEventListener('mouseenter', () => show(t)); t.addEventListener('focus', () => show(t)); });
  });

  /* ---- Bộ ảnh chi tiết sản phẩm ---- */
  $$('.gallery').forEach((g) => {
    const main = $('.main img', g);
    $$('.thumbs button', g).forEach((b) => b.addEventListener('click', () => {
      main.src = $('img', b).src;
      $$('.thumbs button', g).forEach((x) => x.classList.toggle('active', x === b));
    }));
  });

  /* ---- Form liên hệ → gửi email về chủ website ----
     Dùng dịch vụ FormSubmit (formsubmit.co), không cần máy chủ riêng.
     LẦN ĐẦU: khi có người gửi form, FormSubmit gửi 1 email "Activate Form"
     tới hộp thư dưới đây — chủ website bấm xác nhận 1 lần là form hoạt động.
     Sau khi kích hoạt, có thể thay địa chỉ email bằng mã ngẫu nhiên FormSubmit cung cấp
     để ẩn email khỏi mã nguồn. */
  const LEAD_EMAIL = 'admin@saigondep.com.vn';
  const LEAD_ENDPOINT = 'https://formsubmit.co/ajax/' + LEAD_EMAIL;
  const LABELS = {
    name: 'Họ và tên', phone: 'Số điện thoại / Zalo', type: 'Hạng mục quan tâm',
    area: 'Khu vực thi công', budget: 'Ngân sách dự kiến', message: 'Nội dung / nhu cầu',
  };
  $$('[data-lead-form]').forEach((form) => {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const note = $('.form-note', form);
      const raw = Object.fromEntries(new FormData(form));
      if (raw._honey) return; // bẫy chống spam: người thật không thấy, không điền ô này
      const payload = {};
      Object.entries(LABELS).forEach(([k, label]) => {
        if (raw[k] && String(raw[k]).trim()) payload[label] = String(raw[k]).trim();
      });
      payload['Gửi từ trang'] = document.title + ' — ' + location.href;
      payload._subject = `[Website] ${form.dataset.formName || 'Yêu cầu tư vấn'} — ${raw.name || ''} ${raw.phone || ''}`.trim();
      payload._template = 'table';
      payload._captcha = 'false';

      const btn = $('button[type="submit"]', form);
      btn.disabled = true;
      note.className = 'form-note';
      note.textContent = 'Đang gửi…';
      try {
        const res = await fetch(LEAD_ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify(payload),
        });
        const out = await res.json().catch(() => ({}));
        if (!res.ok || String(out.success) !== 'true') throw new Error(out.message || res.status);
        form.reset();
        note.className = 'form-note ok';
        note.textContent = 'Cảm ơn bạn! Saigondep HomeSpa đã nhận yêu cầu và sẽ gọi lại trong thời gian sớm nhất.';
      } catch (err) {
        console.warn('Gửi form thất bại:', err);
        note.className = 'form-note';
        note.textContent = 'Chưa gửi được. Bạn vui lòng gọi hotline 0903 761 308 hoặc nhắn Zalo giúp chúng tôi.';
      } finally {
        btn.disabled = false;
      }
    });
  });

  const y = $('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
})();
