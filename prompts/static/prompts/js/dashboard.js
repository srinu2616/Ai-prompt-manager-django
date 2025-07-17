// Theme Management
function toggleTheme() {
    const body = document.body;
    const themeIcon = document.getElementById('themeIcon');

    if (body.getAttribute('data-theme') === 'dark') {
        body.removeAttribute('data-theme');
        themeIcon.className = 'bi bi-moon';
        localStorage.setItem('theme', 'light');
    } else {
        body.setAttribute('data-theme', 'dark');
        themeIcon.className = 'bi bi-sun';
        localStorage.setItem('theme', 'dark');
    }
}

// Load saved theme on page load
document.addEventListener('DOMContentLoaded', () => {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        document.body.setAttribute('data-theme', 'dark');
        document.getElementById('themeIcon').className = 'bi bi-sun';
    }
});

// Sidebar Navigation Section Management
function showSection(sectionName) {
    // Hide all sections
    const sections = document.querySelectorAll('.content-section');
    sections.forEach(section => section.classList.remove('active'));

    // Show selected section
    const targetSection = document.getElementById(sectionName + '-section');
    if (targetSection) {
        targetSection.classList.add('active', 'fade-in');
    }

    // Update active nav link
    const navLinks = document.querySelectorAll('.sidebar-nav a');
    navLinks.forEach(link => link.classList.remove('active'));

    const activeLink = document.querySelector(`.sidebar-nav a[onclick*="${sectionName}"]`);
    if (activeLink) {
        activeLink.classList.add('active');
    }

    // Close mobile sidebar if open
    if (window.innerWidth <= 768) {
        document.getElementById('sidebar').classList.remove('show');
    }
}

// Sidebar Toggle for mobile
function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    sidebar.classList.toggle('show');
}

// Keyboard Shortcuts and Responsive Handling
document.addEventListener('DOMContentLoaded', () => {
    // Smooth scrolling
    document.documentElement.style.scrollBehavior = 'smooth';

    // Responsive sidebar hide on resize
    window.addEventListener('resize', () => {
        if (window.innerWidth > 768) {
            document.getElementById('sidebar').classList.remove('show');
        }
    });

    // Click outside sidebar to close it on mobile
    document.addEventListener('click', e => {
        const sidebar = document.getElementById('sidebar');
        const toggleBtn = document.querySelector('[onclick="toggleSidebar()"]');

        if (window.innerWidth <= 768 &&
            !sidebar.contains(e.target) &&
            e.target !== toggleBtn &&
            !toggleBtn.contains(e.target)) {
            sidebar.classList.remove('show');
        }
    });
});

// Placeholder for Modal Management (if you decide to use Bootstrap modals later)
function openCreateModal() {
    const modal = new bootstrap.Modal(document.getElementById('createPromptModal'));
    modal.show();
}

// Modal Reset on Close
document.addEventListener('DOMContentLoaded', () => {
    const createPromptModal = document.getElementById('createPromptModal');
    if (createPromptModal) {
        createPromptModal.addEventListener('hidden.bs.modal', function () {
            const form = this.querySelector('form');
            if (form) {
                form.reset();
            }
            document.querySelector('#createPromptModal .modal-title').innerHTML =
                '<i class="bi bi-plus-circle me-2"></i>Create New Prompt';
        });
    }
});

// Notifications (pure frontend alerts)
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type === 'error' ? 'danger' : type} alert-dismissible fade show position-fixed`;
    notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.body.appendChild(notification);

    setTimeout(() => {
        if (notification.parentNode) {
            notification.remove();
        }
    }, 5000);
}

// Placeholder: Analytics Summary function (optional future)
function updateAnalytics() {
    // Fetch prompt stats via AJAX or context values and update DOM
    console.log('Analytics updated');
}

function copyPrompt(text) {
    navigator.clipboard.writeText(text).then(() => {
        // Show toast popup
        const toast = document.getElementById("copy-toast");
        toast.style.display = "block";

        // Hide after 5 seconds
        setTimeout(() => {
            toast.style.display = "none";
        }, 1000);
    }).catch(err => {
        console.error("Failed to copy text: ", err);
    });
}



// Optional: Keyboard Shortcuts
document.addEventListener('keydown', e => {
    // Ctrl/Cmd + N for new prompt modal
    if ((e.ctrlKey || e.metaKey) && e.key === 'n') {
        e.preventDefault();
        openCreateModal();
    }

    // Escape to close mobile sidebar
    if (e.key === 'Escape') {
        const sidebar = document.getElementById('sidebar');
        if (sidebar.classList.contains('show')) {
            sidebar.classList.remove('show');
        }
    }
});


/*
==============================
== FUTURE OPTIONAL FEATURES ==
==============================

// If you plan to bring AJAX filtering:
function searchPrompts() {
    // Fetch filtered prompts via AJAX
}

// If you want category filtering via AJAX:
function filterByCategory(category) {
    // Fetch filtered prompts via AJAX
    showSection('prompts');
}

// Export prompts data (if needed in frontend later)
function exportData() {
    // Optionally fetch and download JSON
    showNotification('Export feature coming soon!', 'info');
}

==============================
*/

// END
