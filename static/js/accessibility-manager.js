/**
 * BigBossizzz Accessibility Manager
 * Comprehensive accessibility features including screen reader support, keyboard navigation, and inclusive UX
 */

class AccessibilityManager {
    constructor() {
        this.isKeyboardNavActive = false;
        this.currentRegion = null;
        this.announcements = [];
        this.focusHistory = [];
        this.skipLinks = [];
        
        this.init();
    }
    
    init() {
        console.log('[INFO] Initializing Accessibility Manager...');
        
        // Create skip links
        this.createSkipLinks();
        
        // Setup keyboard navigation detection
        this.setupKeyboardNavigation();
        
        // Setup focus management
        this.setupFocusManagement();
        
        // Setup ARIA live regions
        this.setupLiveRegions();
        
        // Setup form accessibility
        this.setupFormAccessibility();
        
        // Setup modal accessibility
        this.setupModalAccessibility();
        
        // Setup table accessibility
        this.setupTableAccessibility();
        
        // Setup quiz accessibility
        this.setupQuizAccessibility();
        
        // Setup landmark navigation
        this.setupLandmarkNavigation();
        
        console.log('[INFO] Accessibility Manager initialized successfully');
    }
    
    createSkipLinks() {
        const skipLinksContainer = document.createElement('div');
        skipLinksContainer.className = 'skip-links';
        skipLinksContainer.setAttribute('role', 'navigation');
        skipLinksContainer.setAttribute('aria-label', 'Skip links');
        
        this.skipLinks = [
            { href: '#main-content', text: 'Skip to main content' },
            { href: '#navigation', text: 'Skip to navigation' },
            { href: '#quiz-content', text: 'Skip to quiz' },
            { href: '#footer', text: 'Skip to footer' }
        ];
        
        this.skipLinks.forEach(link => {
            const skipLink = document.createElement('a');
            skipLink.href = link.href;
            skipLink.className = 'skip-link sr-only-focusable';
            skipLink.textContent = link.text;
            skipLink.addEventListener('click', this.handleSkipLinkClick.bind(this));
            skipLinksContainer.appendChild(skipLink);
        });
        
        document.body.insertBefore(skipLinksContainer, document.body.firstChild);
    }
    
    handleSkipLinkClick(event) {
        event.preventDefault();
        const targetId = event.target.getAttribute('href').substring(1);
        const target = document.getElementById(targetId);
        
        if (target) {
            target.focus();
            target.scrollIntoView({ behavior: 'smooth' });
            this.announce(`Skipped to ${event.target.textContent.toLowerCase()}`);
        }
    }
    
    setupKeyboardNavigation() {
        // Detect keyboard usage
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Tab') {
                this.isKeyboardNavActive = true;
                document.body.classList.add('keyboard-nav-active');
            }
        });
        
        // Detect mouse usage
        document.addEventListener('mousedown', () => {
            this.isKeyboardNavActive = false;
            document.body.classList.remove('keyboard-nav-active');
        });
        
        // Custom keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.altKey && e.shiftKey) {
                switch(e.key) {
                    case 'H':
                        this.showKeyboardShortcuts();
                        break;
                    case 'M':
                        this.focusMainContent();
                        break;
                    case 'N':
                        this.focusNavigation();
                        break;
                }
            }
        });
    }
    
    setupFocusManagement() {
        // Track focus changes
        document.addEventListener('focusin', (e) => {
            this.focusHistory.push(e.target);
            if (this.focusHistory.length > 10) {
                this.focusHistory.shift();
            }
        });
        
        // Ensure focus is visible
        document.addEventListener('focusin', (e) => {
            if (e.target.scrollIntoViewIfNeeded) {
                e.target.scrollIntoViewIfNeeded();
            } else {
                e.target.scrollIntoView({ block: 'nearest', inline: 'nearest' });
            }
        });
    }
    
    setupLiveRegions() {
        // Create announcement region
        const announceRegion = document.createElement('div');
        announceRegion.id = 'accessibility-announcements';
        announceRegion.setAttribute('aria-live', 'polite');
        announceRegion.setAttribute('aria-atomic', 'true');
        announceRegion.className = 'sr-only';
        document.body.appendChild(announceRegion);
        
        // Create alert region
        const alertRegion = document.createElement('div');
        alertRegion.id = 'accessibility-alerts';
        alertRegion.setAttribute('aria-live', 'assertive');
        alertRegion.setAttribute('aria-atomic', 'true');
        alertRegion.className = 'sr-only';
        document.body.appendChild(alertRegion);
    }
    
    announce(message, isAlert = false) {
        const regionId = isAlert ? 'accessibility-alerts' : 'accessibility-announcements';
        const region = document.getElementById(regionId);
        
        if (region) {
            // Clear and set new message
            region.textContent = '';
            setTimeout(() => {
                region.textContent = message;
            }, 10);
            
            // Track announcements
            this.announcements.push({
                message,
                timestamp: new Date(),
                isAlert
            });
        }
    }
    
    setupFormAccessibility() {
        // Enhanced form validation announcements
        const forms = document.querySelectorAll('form');
        forms.forEach(form => {
            form.addEventListener('submit', (e) => {
                const invalidFields = form.querySelectorAll(':invalid');
                if (invalidFields.length > 0) {
                    e.preventDefault();
                    this.announceFormErrors(invalidFields);
                    invalidFields[0].focus();
                }
            });
            
            // Real-time validation feedback
            const inputs = form.querySelectorAll('input, select, textarea');
            inputs.forEach(input => {
                input.addEventListener('blur', () => {
                    this.validateField(input);
                });
                
                input.addEventListener('invalid', (e) => {
                    this.announceFieldError(e.target);
                });
            });
        });
    }
    
    announceFormErrors(invalidFields) {
        const errorCount = invalidFields.length;
        const message = `Form has ${errorCount} error${errorCount > 1 ? 's' : ''}. Please review and correct.`;
        this.announce(message, true);
    }
    
    announceFieldError(field) {
        const label = this.getAssociatedLabel(field);
        const labelText = label ? label.textContent : field.name || 'Field';
        const message = `${labelText}: ${field.validationMessage}`;
        this.announce(message, true);
    }
    
    validateField(field) {
        if (field.validity.valid) {
            const label = this.getAssociatedLabel(field);
            const labelText = label ? label.textContent : field.name || 'Field';
            this.announce(`${labelText} is valid`);
        }
    }
    
    getAssociatedLabel(input) {
        // Find associated label
        if (input.id) {
            return document.querySelector(`label[for="${input.id}"]`);
        }
        return input.closest('label') || input.parentElement.querySelector('label');
    }
    
    setupModalAccessibility() {
        // Handle modal opening
        document.addEventListener('show.bs.modal', (e) => {
            const modal = e.target;
            this.setupModalFocus(modal);
            this.announce('Dialog opened');
        });
        
        // Handle modal closing
        document.addEventListener('hide.bs.modal', (e) => {
            this.announce('Dialog closed');
            this.restoreFocus();
        });
    }
    
    setupModalFocus(modal) {
        // Store the element that opened the modal
        this.modalTrigger = document.activeElement;
        
        // Focus the first focusable element in modal
        setTimeout(() => {
            const firstFocusable = modal.querySelector('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])');
            if (firstFocusable) {
                firstFocusable.focus();
            }
        }, 100);
    }
    
    restoreFocus() {
        if (this.modalTrigger && document.body.contains(this.modalTrigger)) {
            this.modalTrigger.focus();
        }
    }
    
    setupTableAccessibility() {
        const tables = document.querySelectorAll('table');
        tables.forEach(table => {
            // Add table caption if missing
            if (!table.caption) {
                const caption = document.createElement('caption');
                caption.textContent = 'Data table';
                caption.className = 'sr-only';
                table.appendChild(caption);
            }
            
            // Add scope attributes to headers
            const headers = table.querySelectorAll('th');
            headers.forEach(header => {
                if (!header.getAttribute('scope')) {
                    // Determine if it's a column or row header
                    const isColumnHeader = header.parentElement.parentElement.tagName === 'THEAD';
                    header.setAttribute('scope', isColumnHeader ? 'col' : 'row');
                }
            });
        });
    }
    
    setupQuizAccessibility() {
        // Monitor quiz questions
        const questions = document.querySelectorAll('.question');
        questions.forEach((question, index) => {
            question.setAttribute('aria-label', `Question ${index + 1}`);
            
            // Add progress information
            const progressInfo = document.createElement('span');
            progressInfo.className = 'sr-only';
            progressInfo.textContent = `Question ${index + 1} of ${questions.length}`;
            question.insertBefore(progressInfo, question.firstChild);
        });
        
        // Monitor answer changes
        const answerInputs = document.querySelectorAll('input[type="radio"], input[type="checkbox"]');
        answerInputs.forEach(input => {
            input.addEventListener('change', () => {
                const questionText = input.closest('.question')?.querySelector('.question-text')?.textContent;
                this.announce(`Answer selected for: ${questionText}`);
            });
        });
    }
    
    setupLandmarkNavigation() {
        // Add navigation shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.altKey) {
                switch(e.key) {
                    case '1':
                        this.navigateToLandmark('main');
                        break;
                    case '2':
                        this.navigateToLandmark('navigation');
                        break;
                    case '3':
                        this.navigateToLandmark('complementary');
                        break;
                    case '4':
                        this.navigateToLandmark('contentinfo');
                        break;
                }
            }
        });
    }
    
    navigateToLandmark(role) {
        const landmark = document.querySelector(`[role="${role}"]`);
        if (landmark) {
            landmark.focus();
            this.announce(`Navigated to ${role}`);
        }
    }
    
    focusMainContent() {
        const main = document.querySelector('main, [role="main"], #main-content');
        if (main) {
            main.focus();
            this.announce('Focused main content');
        }
    }
    
    focusNavigation() {
        const nav = document.querySelector('nav, [role="navigation"]');
        if (nav) {
            nav.focus();
            this.announce('Focused navigation');
        }
    }
    
    showKeyboardShortcuts() {
        const shortcuts = [
            'Alt+Shift+H: Show keyboard shortcuts',
            'Alt+Shift+M: Focus main content',
            'Alt+Shift+N: Focus navigation',
            'Alt+1-4: Navigate to landmarks'
        ];
        
        this.announce(`Available keyboard shortcuts: ${shortcuts.join(', ')}`);
    }
}

// Initialize accessibility when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        window.accessibilityManager = new AccessibilityManager();
    });
} else {
    window.accessibilityManager = new AccessibilityManager();
}