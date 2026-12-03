/* 标书.com — PPT 演示式首页交互 */
(function () {
  'use strict';

  var deck = document.getElementById('deck');
  if (!deck) { return; }

  var slides = Array.prototype.slice.call(deck.querySelectorAll('.deck-slide'));
  var total = slides.length;
  if (!total) { return; }

  var counter = deck.querySelector('[data-deck-counter]');
  var progress = deck.querySelector('[data-deck-progress]');
  var overlay = deck.querySelector('.deck-overlay');
  var overviewPanel = deck.querySelector('[data-panel="overview"]');
  var textPanel = deck.querySelector('[data-panel="text"]');
  var overlayTitle = deck.querySelector('[data-overlay-title]');
  var overlayBody = deck.querySelector('[data-overlay-body]');
  var items = Array.prototype.slice.call(deck.querySelectorAll('.overview-item'));
  var current = 0;
  var inView = true;

  function pad(n) { return n < 10 ? '0' + n : String(n); }

  function show(index) {
    current = ((index % total) + total) % total;
    slides.forEach(function (slide, i) {
      var active = i === current;
      slide.classList.toggle('is-active', active);
      slide.setAttribute('aria-hidden', active ? 'false' : 'true');
    });
    if (counter) { counter.textContent = pad(current + 1) + ' / ' + total; }
    if (progress) { progress.style.width = ((current + 1) / total * 100) + '%'; }
    items.forEach(function (item, i) {
      item.classList.toggle('is-active', i === current);
      item.setAttribute('aria-current', i === current ? 'true' : 'false');
    });
  }

  function closeOverlay() {
    if (!overlay) { return; }
    overlay.classList.remove('open');
    overlay.setAttribute('aria-hidden', 'true');
  }

  function openOverlay(type) {
    if (!overlay) { return; }
    overlay.setAttribute('aria-hidden', 'false');
    overlay.classList.add('open');
    if (type === 'overview') {
      if (overlayTitle) { overlayTitle.textContent = '全部页面 · ' + total + ' 页'; }
      if (overviewPanel) { overviewPanel.hidden = false; }
      if (textPanel) { textPanel.hidden = true; }
      if (overlayBody) { overlayBody.innerHTML = ''; }
    } else {
      var source = slides[current].querySelector('[data-fulltext]');
      if (overlayTitle) { overlayTitle.textContent = '第 ' + (current + 1) + ' 页 · ' + (slides[current].dataset.title || ''); }
      if (overviewPanel) { overviewPanel.hidden = true; }
      if (textPanel) { textPanel.hidden = false; }
      if (overlayBody) { overlayBody.innerHTML = source ? source.innerHTML : ''; }
    }
    var close = deck.querySelector('.deck-close');
    if (close) { close.focus(); }
  }

  deck.querySelector('[data-deck-prev]').addEventListener('click', function () { show(current - 1); });
  deck.querySelector('[data-deck-next]').addEventListener('click', function () { show(current + 1); });
  deck.querySelector('[data-deck-overview]').addEventListener('click', function () { openOverlay('overview'); });
  deck.querySelector('[data-deck-text]').addEventListener('click', function () { openOverlay('text'); });
  var closeBtn = deck.querySelector('.deck-close');
  if (closeBtn) { closeBtn.addEventListener('click', closeOverlay); }
  if (overlay) {
    overlay.addEventListener('click', function (e) { if (e.target === overlay) { closeOverlay(); } });
  }
  items.forEach(function (item) {
    item.addEventListener('click', function () {
      show(Number(item.dataset.index));
      closeOverlay();
    });
  });

  document.addEventListener('keydown', function (e) {
    if (!inView) { return; }
    if (overlay && overlay.classList.contains('open')) {
      if (e.key === 'Escape') { closeOverlay(); }
      return;
    }
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
      e.preventDefault(); show(current + 1);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault(); show(current - 1);
    } else if (e.key === 'Home') {
      e.preventDefault(); show(0);
    } else if (e.key === 'End') {
      e.preventDefault(); show(total - 1);
    }
  });

  var startX = 0, startY = 0;
  deck.addEventListener('touchstart', function (e) {
    startX = e.changedTouches[0].clientX;
    startY = e.changedTouches[0].clientY;
  }, { passive: true });
  deck.addEventListener('touchend', function (e) {
    var dx = e.changedTouches[0].clientX - startX;
    var dy = e.changedTouches[0].clientY - startY;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) {
      show(current + (dx < 0 ? 1 : -1));
    }
  }, { passive: true });

  if ('IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      inView = entries[0].isIntersecting;
    }, { threshold: .25 });
    observer.observe(deck);
  }

  show(0);
})();
