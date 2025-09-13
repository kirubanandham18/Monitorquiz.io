/**
 * BigBossizzz Voice Commands
 * Accessibility-focused voice control system for quiz navigation and interaction
 */

class VoiceCommandsManager {
    constructor() {
        this.recognition = null;
        this.isListening = false;
        this.isSupported = false;
        this.commands = new Map();
        this.currentContext = 'general';
        this.confidenceThreshold = 0.7;
        this.voiceIndicator = null;
        this.lastCommand = null;
        this.commandHistory = [];
        
        this.init();
    }
    
    init() {
        console.log('[INFO] Initializing Voice Commands Manager...');
        
        // Check browser support
        this.checkSupport();
        
        if (!this.isSupported) {
            console.log('[INFO] Voice commands not supported in this browser - skipping initialization');
            return;
        }
        
        // Setup speech recognition
        this.setupSpeechRecognition();
        
        // Define voice commands
        this.defineCommands();
        
        // Setup voice indicator UI
        this.setupVoiceIndicator();
        
        // Setup keyboard shortcuts for voice control
        this.setupKeyboardShortcuts();
        
        // Setup context detection
        this.setupContextDetection();
        
        console.log('[INFO] Voice Commands Manager initialized successfully');
    }
    
    checkSupport() {
        this.isSupported = 'webkitSpeechRecognition' in window || 'SpeechRecognition' in window;
        
        if (this.isSupported) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            this.recognition = new SpeechRecognition();
        }
    }
    
    setupSpeechRecognition() {
        if (!this.recognition) return;
        
        // Configure speech recognition
        this.recognition.continuous = false;
        this.recognition.interimResults = false;
        this.recognition.lang = 'en-US';
        this.recognition.maxAlternatives = 3;
        
        // Event listeners
        this.recognition.onstart = this.handleRecognitionStart.bind(this);
        this.recognition.onresult = this.handleRecognitionResult.bind(this);
        this.recognition.onerror = this.handleRecognitionError.bind(this);
        this.recognition.onend = this.handleRecognitionEnd.bind(this);
    }
    
    defineCommands() {
        // Basic navigation commands
        this.addCommand('general', ['go home', 'home'], () => {
            window.location.href = '/';
            this.announce('Going to homepage');
        });
        
        this.addCommand('general', ['dashboard'], () => {
            const dashboardLink = document.querySelector('a[href*="dashboard"]');
            if (dashboardLink) {
                dashboardLink.click();
                this.announce('Opening dashboard');
            } else {
                this.announce('Dashboard not found');
            }
        });
        
        this.addCommand('general', ['help', 'voice help'], () => {
            this.showVoiceHelp();
        });
        
        this.addCommand('general', ['stop listening'], () => {
            this.stopListening();
            this.announce('Voice commands disabled');
        });
    }
    
    addCommand(context, phrases, callback) {
        if (!this.commands.has(context)) {
            this.commands.set(context, []);
        }
        
        phrases.forEach(phrase => {
            this.commands.get(context).push({
                phrase: phrase.toLowerCase(),
                callback: callback
            });
        });
    }
    
    setupVoiceIndicator() {
        // Create voice indicator UI element
        this.voiceIndicator = document.createElement('div');
        this.voiceIndicator.className = 'voice-indicator';
        this.voiceIndicator.innerHTML = '<i class="fas fa-microphone"></i>';
        this.voiceIndicator.style.cssText = `
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: #007bff;
            color: white;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            display: none;
            align-items: center;
            justify-content: center;
            z-index: 1000;
            cursor: pointer;
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        `;
        document.body.appendChild(this.voiceIndicator);
        
        this.voiceIndicator.addEventListener('click', () => {
            this.toggleListening();
        });
    }
    
    setupKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.altKey && e.key === 'v') {
                e.preventDefault();
                this.toggleListening();
            }
        });
    }
    
    setupContextDetection() {
        // Detect page context for appropriate commands
        if (window.location.pathname.includes('/quiz/')) {
            this.currentContext = 'quiz';
        } else if (window.location.pathname.includes('/dashboard')) {
            this.currentContext = 'dashboard';
        } else {
            this.currentContext = 'general';
        }
    }
    
    handleRecognitionStart() {
        this.isListening = true;
        this.voiceIndicator.style.background = '#dc3545';
        console.log('[INFO] Voice recognition started');
    }
    
    handleRecognitionResult(event) {
        const result = event.results[0];
        if (result.confidence > this.confidenceThreshold) {
            const transcript = result[0].transcript.toLowerCase().trim();
            this.processCommand(transcript);
        }
    }
    
    handleRecognitionError(event) {
        console.error('[ERROR] Voice recognition error:', event.error);
        this.stopListening();
    }
    
    handleRecognitionEnd() {
        this.isListening = false;
        this.voiceIndicator.style.background = '#007bff';
        console.log('[INFO] Voice recognition ended');
    }
    
    processCommand(transcript) {
        const contextCommands = this.commands.get(this.currentContext) || [];
        const generalCommands = this.commands.get('general') || [];
        const allCommands = [...contextCommands, ...generalCommands];
        
        for (const command of allCommands) {
            if (transcript.includes(command.phrase)) {
                command.callback();
                this.lastCommand = command.phrase;
                this.commandHistory.push({ phrase: command.phrase, timestamp: Date.now() });
                return;
            }
        }
        
        this.announce('Command not recognized');
    }
    
    toggleListening() {
        if (!this.isSupported) {
            this.announce('Voice commands not supported');
            return;
        }
        
        if (this.isListening) {
            this.stopListening();
        } else {
            this.startListening();
        }
    }
    
    startListening() {
        if (!this.recognition || this.isListening) return;
        
        try {
            this.recognition.start();
            this.voiceIndicator.style.display = 'flex';
        } catch (error) {
            console.error('[ERROR] Failed to start voice recognition:', error);
        }
    }
    
    stopListening() {
        if (!this.recognition || !this.isListening) return;
        
        this.recognition.stop();
        this.voiceIndicator.style.display = 'none';
    }
    
    announce(message) {
        console.log('[VOICE]', message);
        
        // Create announcement for screen readers
        const announcement = document.createElement('div');
        announcement.setAttribute('aria-live', 'polite');
        announcement.className = 'sr-only';
        announcement.textContent = message;
        document.body.appendChild(announcement);
        
        setTimeout(() => {
            document.body.removeChild(announcement);
        }, 1000);
    }
    
    showVoiceHelp() {
        const commands = [
            'Say "Go home" to navigate to homepage',
            'Say "Dashboard" to open dashboard',
            'Say "Help" to show this help',
            'Say "Stop listening" to disable voice commands',
            'Press Ctrl+Alt+V to toggle voice commands'
        ];
        
        this.announce('Available commands: ' + commands.join('. '));
    }
}

// Initialize voice commands manager
document.addEventListener('DOMContentLoaded', () => {
    try {
        window.voiceCommandsManager = new VoiceCommandsManager();
    } catch (error) {
        console.error('[ERROR] Failed to initialize Voice Commands Manager:', error);
    }
});