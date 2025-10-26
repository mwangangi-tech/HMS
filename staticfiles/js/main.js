// Hospital Management System - Modern JavaScript Enhancements

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all modern features
    initAnimations();
    initInteractiveElements();
    initNotifications();
    initFormEnhancements();
    initCharts();
});

// Smooth animations and transitions
function initAnimations() {
    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.card-modern, .stats-card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
        card.classList.add('animate-fade-in-up');
    });
}

// Interactive elements
function initInteractiveElements() {
    // Enhanced dropdowns
    const dropdowns = document.querySelectorAll('.dropdown');
    dropdowns.forEach(dropdown => {
        dropdown.addEventListener('show.bs.dropdown', function() {
            this.querySelector('.dropdown-menu').classList.add('animate-fade-in-up');
        });
    });

    // Tooltip initialization
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            if (alert.classList.contains('show')) {
                const bsAlert = new bootstrap.Alert(alert);
                bsAlert.close();
            }
        }, 5000);
    });
}

// Notification system
function initNotifications() {
    // You can extend this for real-time notifications
    console.log('Notification system initialized');
}

// Form enhancements
function initFormEnhancements() {
    // Add floating labels effect
    const formInputs = document.querySelectorAll('.form-control');
    formInputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.parentElement.classList.add('focused');
        });
        
        input.addEventListener('blur', function() {
            if (!this.value) {
                this.parentElement.classList.remove('focused');
            }
        });
    });

    // Password strength indicator
    const passwordInputs = document.querySelectorAll('input[type="password"]');
    passwordInputs.forEach(input => {
        input.addEventListener('input', function() {
            checkPasswordStrength(this.value, this);
        });
    });
}

function checkPasswordStrength(password, input) {
    // Simple password strength check
    let strength = 0;
    if (password.length >= 8) strength++;
    if (password.match(/[a-z]/) && password.match(/[A-Z]/)) strength++;
    if (password.match(/\d/)) strength++;
    if (password.match(/[^a-zA-Z\d]/)) strength++;

    const strengthMeter = input.parentElement.querySelector('.password-strength') || createStrengthMeter(input);
    updateStrengthMeter(strengthMeter, strength);
}

function createStrengthMeter(input) {
    const meter = document.createElement('div');
    meter.className = 'password-strength mt-2';
    meter.innerHTML = `
        <div class="progress" style="height: 5px;">
            <div class="progress-bar" role="progressbar" style="width: 0%"></div>
        </div>
        <small class="text-muted">Password strength: <span class="strength-text">Weak</span></small>
    `;
    input.parentElement.appendChild(meter);
    return meter;
}

function updateStrengthMeter(meter, strength) {
    const progressBar = meter.querySelector('.progress-bar');
    const strengthText = meter.querySelector('.strength-text');
    
    const levels = ['Weak', 'Fair', 'Good', 'Strong', 'Very Strong'];
    const colors = ['danger', 'warning', 'info', 'primary', 'success'];
    const widths = ['25%', '50%', '75%', '90%', '100%'];
    
    progressBar.style.width = widths[strength] || '0%';
    progressBar.className = `progress-bar bg-${colors[strength] || 'danger'}`;
    strengthText.textContent = levels[strength] || 'Weak';
}

// Chart.js initialization for dashboard
function initCharts() {
    // This would be called when charts are needed
    // You can initialize Chart.js instances here based on data attributes
    const chartElements = document.querySelectorAll('[data-chart]');
    chartElements.forEach(element => {
        const chartType = element.getAttribute('data-chart-type');
        const chartData = JSON.parse(element.getAttribute('data-chart-data'));
        createChart(element, chartType, chartData);
    });
}

function createChart(element, type, data) {
    // Chart.js implementation would go here
    // This is a placeholder for actual chart implementation
    console.log(`Creating ${type} chart for`, data);
}

// Utility functions
const HMS = {
    // Show loading state
    showLoading: function(element) {
        element.classList.add('loading');
    },
    
    // Hide loading state
    hideLoading: function(element) {
        element.classList.remove('loading');
    },
    
    // Format date
    formatDate: function(date) {
        return new Date(date).toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        });
    },
    
    // Format currency
    formatCurrency: function(amount) {
        return new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: 'USD'
        }).format(amount);
    },
    
    // Debounce function for search inputs
    debounce: function(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
};

// Make HMS utilities globally available
window.HMS = HMS;