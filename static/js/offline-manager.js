/**
 * BigBossizzz Offline Manager
 * Simple offline support - disabled for better performance
 */

class OfflineManager {
    constructor() {
        this.isOnline = navigator.onLine;
        this.init();
    }
    
    init() {
        console.log('[INFO] Initializing Offline Manager (Lightweight Mode)...');
        
        // Simple connectivity detection only
        this.setupConnectivityDetection();
        
        console.log('[INFO] Offline Manager initialized successfully');
    }
    
    setupConnectivityDetection() {
        // Basic online/offline detection
        window.addEventListener('online', () => {
            this.isOnline = true;
            console.log('[INFO] Connection restored');
        });
        
        window.addEventListener('offline', () => {
            this.isOnline = false;
            console.log('[INFO] Connection lost');
        });
        
        // Initial check
        this.isOnline = navigator.onLine;
    }
    
    // Stub methods for compatibility
    checkConnectivity() {
        this.isOnline = navigator.onLine;
    }
    
    handleOnline() {
        console.log('[INFO] Online');
    }
    
    handleOffline() {
        console.log('[INFO] Offline');
    }
}

// Initialize offline manager
document.addEventListener('DOMContentLoaded', () => {
    try {
        window.offlineManager = new OfflineManager();
    } catch (error) {
        console.error('[ERROR] Failed to initialize Offline Manager:', error);
    }
});