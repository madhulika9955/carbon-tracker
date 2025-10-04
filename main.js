// main.js

// Sidebar toggle for mobile
const sidebar = document.querySelector('aside.sidebar');
const sidebarToggle = document.getElementById('sidebarToggle');
const mobileSidebarToggle = document.getElementById('mobileSidebarToggle');

if (mobileSidebarToggle) {
  mobileSidebarToggle.addEventListener('click', () => {
    sidebar.classList.add('open');
  });
}

if (sidebarToggle) {
  sidebarToggle.addEventListener('click', () => {
    sidebar.classList.remove('open');
  });
}

// Example: Badge filter (earned vs locked) - optional
const filterButtons = document.querySelectorAll('.filter-badge-btn');
const badges = document.querySelectorAll('.badge-card');

filterButtons.forEach(button => {
  button.addEventListener('click', () => {
    const filter = button.dataset.filter; // e.g. 'earned', 'locked', 'all'
    badges.forEach(badge => {
      if (filter === 'all') {
        badge.style.display = '';
      } else if (badge.classList.contains(`badge-${filter}`)) {
        badge.style.display = '';
      } else {
        badge.style.display = 'none';
      }
    });
    filterButtons.forEach(btn => btn.classList.remove('active'));
    button.classList.add('active');
  });
});
