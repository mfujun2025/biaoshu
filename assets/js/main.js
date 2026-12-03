/* 标书.com — 轻量交互脚本 */
(function () {
  'use strict';

  // 移动端菜单
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? '关闭菜单' : '打开菜单');
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); });
    });
  }

  // 当前栏目高亮
  var path = window.location.pathname.replace(/\/index\.html$/, '/');
  document.querySelectorAll('.main-nav a').forEach(function (a) {
    var href = a.getAttribute('href');
    if (href === '/' && path === '/') { a.classList.add('active'); return; }
    if (href !== '/' && href !== '#' && path.indexOf(href.replace(/^\//, '')) === 0) {
      a.classList.add('active');
    }
  });

  // 页脚年份
  var year = document.querySelector('[data-year]');
  if (year) { year.textContent = new Date().getFullYear(); }

  // 资讯列表关键词筛选
  var search = document.querySelector('[data-article-search]');
  var cards = Array.prototype.slice.call(document.querySelectorAll('[data-article-card]'));
  var empty = document.querySelector('[data-article-empty]');
  if (search && cards.length) {
    search.addEventListener('input', function () {
      var q = search.value.trim().toLowerCase();
      var count = 0;
      cards.forEach(function (card) {
        var hit = !q || card.textContent.toLowerCase().indexOf(q) > -1 || (card.dataset.tags || '').toLowerCase().indexOf(q) > -1;
        card.style.display = hit ? '' : 'none';
        if (hit) { count++; }
      });
      if (empty) { empty.style.display = count ? 'none' : 'block'; }
    });
  }
})();
