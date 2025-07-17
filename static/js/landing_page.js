        // Add Boxicons
        const boxiconsLink = document.createElement('link');
        boxiconsLink.href = 'https://unpkg.com/boxicons@2.1.4/css/boxicons.min.css';
        boxiconsLink.rel = 'stylesheet';
        document.head.appendChild(boxiconsLink);

        // Create floating particles
        function createParticles() {
            const particles = document.getElementById('particles');
            for (let i = 0; i < 50; i++) {
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.animationDelay = Math.random() * 20 + 's';
                particle.style.animationDuration = (Math.random() * 10 + 15) + 's';
                particles.appendChild(particle);
            }
        }

        // Real-time counter updates
        function updateCounters() {
            const promptCount = document.getElementById('promptCount');
            const userCount = document.getElementById('userCount');
            const teamCount = document.getElementById('teamCount');
            const savedTime = document.getElementById('savedTime');

            setInterval(() => {
                // Simulate real-time updates
                if (Math.random() > 0.7) {
                    const currentPrompts = parseInt(promptCount.textContent.replace(',', ''));
                    promptCount.textContent = (currentPrompts + Math.floor(Math.random() * 3)).toLocaleString();
                }
                
                if (Math.random() > 0.8) {
                    const currentUsers = parseInt(userCount.textContent.replace(',', ''));
                    userCount.textContent = (currentUsers + Math.floor(Math.random() * 2)).toLocaleString();
                }
                
                if (Math.random() > 0.9) {
                    const currentTeams = parseInt(teamCount.textContent);
                    teamCount.textContent = (currentTeams + 1).toLocaleString();
                }
            }, 3000);
        }

        // Navigation scroll effect
        window.addEventListener('scroll', () => {
            const nav = document.querySelector('nav');
            if (window.scrollY > 100) {
                nav.style.background = 'rgba(15, 15, 35, 0.95)';
            } else {
                nav.style.background = 'rgba(15, 15, 35, 0.9)';
            }
        });

        // Smooth scrolling for anchor links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });

        // User management and auth system (Client-side only for demo purposes)
        let users = [{ 
            username: 'demo', 
            password: 'demo123', 
            firstName: 'Demo', 
            lastName: 'User', 
            email: 'demo@example.com' 
        }];

        // Modal and form management
        function showModal() {
            document.getElementById('authModal').style.display = 'flex'; // Use flex to center
            document.body.style.overflow = 'hidden'; // Prevent background scrolling
        }

        function closeModal() {
            document.getElementById('authModal').style.display = 'none';
            document.body.style.overflow = 'auto'; // Restore background scrolling
            clearMessages();
        }

        function showAuthForm(containerId) {
            showModal();
            document.querySelectorAll('.form-container').forEach(f => {
                f.classList.remove('active');
                // Reset scroll position for hidden forms
                f.scrollTop = 0; 
            });
            document.getElementById(containerId).classList.add('active');
            clearMessages(); // Clear messages when showing a new form
        }

        function showWelcomeMessage() {
            showModal();
            document.querySelectorAll('.form-container').forEach(f => {
                f.classList.remove('active');
                f.scrollTop = 0;
            });
            document.getElementById('welcomeMessageContainer').classList.add('active');
            clearMessages(); // Clear messages when showing welcome
        }

        function showDashboard(user) {
            document.querySelectorAll('.form-container').forEach(f => {
                f.classList.remove('active');
                f.scrollTop = 0;
            });
            document.getElementById('dashboardContainer').classList.add('active');
            document.getElementById('welcomeText').textContent = `Hello ${user.firstName} ${user.lastName}! Ready to revolutionize your AI workflow?`;
            clearMessages(); // Clear messages when showing dashboard
        }

        function clearMessages() {
            const messages = ['registerMessage', 'loginMessage'];
            messages.forEach(id => {
                const element = document.getElementById(id);
                if (element) element.innerHTML = '';
            });
        }

        function showMessage(id, msg, type) {
            const container = document.getElementById(id);
            if (container) {
                container.innerHTML = `<div class="message ${type}">${msg}</div>`;
                // Auto-hide message after 5 seconds
                setTimeout(() => container.innerHTML = '', 5000);
            }
        }

        function logout() {
            closeModal();
            // Reset forms after logout
            setTimeout(() => {
                document.getElementById('loginForm').reset();
                document.getElementById('registerForm').reset();
            }, 300);
        }

        function forgotPassword() {
            alert("Password reset link will be sent to your email address! (This is a demo feature)");
        }

        function togglePassword(id, icon) {
            const input = document.getElementById(id);
            if (input) {
                const visible = input.type === 'text';
                input.type = visible ? 'password' : 'text';
                icon.className = visible ? 'bx bx-show' : 'bx bx-hide';
            }
        }

        // Dashboard actions
        function startTour() {
            alert("🎉 Welcome tour coming soon! You'll learn how to create, organize, and optimize your AI prompts.");
        }

        function createFirstPrompt() {
            alert("🚀 Prompt creation wizard coming soon! Start building your first AI prompt template.");
        }

        // Form submissions
        document.addEventListener('DOMContentLoaded', function() {
            // Register form
            const registerForm = document.getElementById('registerForm');
            if (registerForm) {
                registerForm.addEventListener('submit', function (e) {
                    e.preventDefault();
                    const btn = this.querySelector('.btn');
                    btn.disabled = true;
                    btn.textContent = 'Creating Account...';
                    clearMessages(); // Clear previous messages

                    const firstName = document.getElementById('firstName').value.trim();
                    const lastName = document.getElementById('lastName').value.trim();
                    const email = document.getElementById('email').value.trim();
                    const username = document.getElementById('username').value.trim();
                    const password = document.getElementById('password').value;
                    const confirmPassword = document.getElementById('confirmPassword').value;
                    const terms = document.getElementById('terms').checked;

                    // Basic Validation
                    if (!firstName || !lastName || !email || !username || !password || !confirmPassword) {
                        showMessage('registerMessage', 'All fields are required.', 'error');
                        btn.disabled = false;
                        btn.textContent = 'Create Account';
                        return;
                    }

                    if (password.length < 6) {
                        showMessage('registerMessage', 'Password must be at least 6 characters long.', 'error');
                        btn.disabled = false;
                        btn.textContent = 'Create Account';
                        return;
                    }

                    if (password !== confirmPassword) {
                        showMessage('registerMessage', 'Passwords do not match.', 'error');
                        btn.disabled = false;
                        btn.textContent = 'Create Account';
                        return;
                    }
                    
                    if (!terms) {
                        showMessage('registerMessage', 'Please accept the terms and conditions.', 'error');
                        btn.disabled = false;
                        btn.textContent = 'Create Account';
                        return;
                    }
                    
                    if (users.some(u => u.username.toLowerCase() === username.toLowerCase() || u.email.toLowerCase() === email.toLowerCase())) {
                        showMessage('registerMessage', 'Username or email already exists.', 'error');
                        btn.disabled = false;
                        btn.textContent = 'Create Account';
                        return;
                    }

                    // Simulate API call delay
                    setTimeout(() => {
                        // Success
                        users.push({ username, password, firstName, lastName, email });
                        showMessage('registerMessage', '🎉 Account created successfully! Redirecting to login...', 'success');

                        // Redirect to login after a short delay
                        setTimeout(() => {
                            showAuthForm('loginContainer');
                            // Pre-fill username in login form
                            document.getElementById('loginUser').value = username;
                            btn.disabled = false;
                            btn.textContent = 'Create Account';
                        }, 1500);
                    }, 1000); // Simulate network delay
                });
            }

            // Login form
            const loginForm = document.getElementById('loginForm');
            if (loginForm) {
                loginForm.addEventListener('submit', function (e) {
                    e.preventDefault();
                    const btn = this.querySelector('.btn');
                    btn.disabled = true;
                    btn.textContent = 'Signing In...';
                    clearMessages(); // Clear previous messages

                    const loginUser = document.getElementById('loginUser').value.trim();
                    const loginPass = document.getElementById('loginPass').value;

                    if (!loginUser || !loginPass) {
                        showMessage('loginMessage', 'Please enter username/email and password.', 'error');
                        btn.disabled = false;
                        btn.textContent = 'Sign In';
                        return;
                    }

                    // Find user by username or email
                    const user = users.find(u => 
                        (u.username.toLowerCase() === loginUser.toLowerCase() || u.email.toLowerCase() === loginUser.toLowerCase()) && 
                        u.password === loginPass
                    );

                    // Simulate API call delay
                    setTimeout(() => {
                        if (user) {
                            showMessage('loginMessage', '🎉 Login successful! Welcome back!', 'success');
                            setTimeout(() => {
                                showDashboard(user);
                                btn.disabled = false;
                                btn.textContent = 'Sign In';
                            }, 1000);
                        } else {
                            showMessage('loginMessage', 'Invalid username/email or password.', 'error');
                            btn.disabled = false;
                            btn.textContent = 'Sign In';
                        }
                    }, 1000); // Simulate network delay
                });
            }
        });

        // Close modal when clicking outside
        window.addEventListener('click', function(event) {
            const modal = document.getElementById('authModal');
            if (event.target === modal) {
                closeModal();
            }
        });

        // Close modal with Escape key
        window.addEventListener('keydown', function(event) {
            if (event.key === 'Escape') {
                closeModal();
            }
        });

        // Initialize
        document.addEventListener('DOMContentLoaded', () => {
            createParticles();
            updateCounters();
        });