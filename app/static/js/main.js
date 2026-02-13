document.addEventListener('DOMContentLoaded', () => {
    const token = localStorage.getItem('token');
    const user = JSON.parse(localStorage.getItem('user') || '{}');

    const loginLink = document.getElementById('loginLink');
    const registerLink = document.getElementById('registerLink');
    const logoutLink = document.getElementById('logoutLink');
    const navLinks = document.getElementById('navLinks');

    if (token) {
        if (loginLink) loginLink.classList.add('hidden');
        if (registerLink) registerLink.classList.add('hidden');
        if (logoutLink) {
            logoutLink.classList.remove('hidden');
            logoutLink.addEventListener('click', (e) => {
                e.preventDefault();
                logout();
            });
        }
        
        // Add additional authenticated links
        if (!document.getElementById('dashLink')) {
            const dashLink = document.createElement('a');
            dashLink.href = '/dashboard';
            dashLink.className = 'nav-link';
            dashLink.id = 'dashLink';
            dashLink.textContent = 'Dashboard';
            navLinks.insertBefore(dashLink, logoutLink);
        }
    }

    function logout() {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/login';
    }
});
