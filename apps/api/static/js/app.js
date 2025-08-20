/**
 * NumbersMadeEasy API - Main JavaScript
 * 
 * This file contains utility functions and interactive features
 * for the NumbersMadeEasy API frontend.
 */

// API Configuration
const API_CONFIG = {
    baseUrl: window.location.origin,
    endpoints: {
        health: '/health',
        docs: '/docs',
        redoc: '/redoc',
        openapi: '/openapi.json'
    }
};

// Utility Functions
class APIUtils {
    /**
     * Make an API request with proper error handling
     * @param {string} endpoint - API endpoint
     * @param {Object} options - Request options
     * @returns {Promise} - Response promise
     */
    static async makeRequest(endpoint, options = {}) {
        try {
            const response = await fetch(`${API_CONFIG.baseUrl}${endpoint}`, {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                ...options
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('API request failed:', error);
            throw error;
        }
    }

    /**
     * Check API health status
     * @returns {Promise<Object>} - Health status
     */
    static async checkHealth() {
        return this.makeRequest(API_CONFIG.endpoints.health);
    }

    /**
     * Get OpenAPI specification
     * @returns {Promise<Object>} - OpenAPI spec
     */
    static async getOpenAPI() {
        return this.makeRequest(API_CONFIG.endpoints.openapi);
    }
}

// UI Components
class UIComponents {
    /**
     * Show a notification message
     * @param {string} message - Message to display
     * @param {string} type - Message type (success, warning, error)
     * @param {number} duration - Display duration in milliseconds
     */
    static showNotification(message, type = 'info', duration = 5000) {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        
        // Add styles
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 1rem 1.5rem;
            border-radius: 6px;
            color: white;
            font-weight: 500;
            z-index: 1000;
            animation: slideIn 0.3s ease-out;
        `;

        // Set background color based on type
        const colors = {
            success: '#10b981',
            warning: '#f59e0b',
            error: '#ef4444',
            info: '#3b82f6'
        };
        notification.style.backgroundColor = colors[type] || colors.info;

        document.body.appendChild(notification);

        // Auto remove after duration
        setTimeout(() => {
            notification.style.animation = 'slideOut 0.3s ease-in';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }, duration);
    }

    /**
     * Create a loading spinner
     * @param {string} text - Loading text
     * @returns {HTMLElement} - Spinner element
     */
    static createSpinner(text = 'Loading...') {
        const spinner = document.createElement('div');
        spinner.className = 'spinner';
        spinner.innerHTML = `
            <div class="spinner-icon"></div>
            <div class="spinner-text">${text}</div>
        `;
        
        spinner.style.cssText = `
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 2rem;
        `;

        return spinner;
    }

    /**
     * Format API response for display
     * @param {Object} data - Response data
     * @returns {string} - Formatted HTML
     */
    static formatResponse(data) {
        return `<pre><code>${JSON.stringify(data, null, 2)}</code></pre>`;
    }
}

// Event Handlers
class EventHandlers {
    /**
     * Initialize event listeners
     */
    static init() {
        // Health check button
        const healthBtn = document.getElementById('health-check');
        if (healthBtn) {
            healthBtn.addEventListener('click', this.handleHealthCheck);
        }

        // API docs buttons
        const docsBtn = document.getElementById('api-docs');
        if (docsBtn) {
            docsBtn.addEventListener('click', () => {
                window.open(`${API_CONFIG.baseUrl}${API_CONFIG.endpoints.docs}`, '_blank');
            });
        }

        const redocBtn = document.getElementById('redoc-docs');
        if (redocBtn) {
            redocBtn.addEventListener('click', () => {
                window.open(`${API_CONFIG.baseUrl}${API_CONFIG.endpoints.redoc}`, '_blank');
            });
        }

        // Copy to clipboard functionality
        this.initCopyButtons();
    }

    /**
     * Handle health check button click
     */
    static async handleHealthCheck() {
        const button = document.getElementById('health-check');
        const resultDiv = document.getElementById('health-result');
        
        if (!button || !resultDiv) return;

        // Show loading state
        button.disabled = true;
        button.textContent = 'Checking...';
        resultDiv.innerHTML = UIComponents.createSpinner('Checking API health...').outerHTML;

        try {
            const health = await APIUtils.checkHealth();
            resultDiv.innerHTML = `
                <div class="status status-success">
                    ✅ API is healthy! Status: ${health.status}
                </div>
                ${UIComponents.formatResponse(health)}
            `;
            UIComponents.showNotification('Health check completed successfully!', 'success');
        } catch (error) {
            resultDiv.innerHTML = `
                <div class="status status-error">
                    ❌ Health check failed: ${error.message}
                </div>
            `;
            UIComponents.showNotification('Health check failed!', 'error');
        } finally {
            button.disabled = false;
            button.textContent = 'Check Health';
        }
    }

    /**
     * Initialize copy to clipboard buttons
     */
    static initCopyButtons() {
        document.querySelectorAll('.copy-btn').forEach(button => {
            button.addEventListener('click', async (e) => {
                const targetId = button.getAttribute('data-target');
                const targetElement = document.getElementById(targetId);
                
                if (!targetElement) return;

                try {
                    await navigator.clipboard.writeText(targetElement.textContent);
                    UIComponents.showNotification('Copied to clipboard!', 'success', 2000);
                } catch (error) {
                    UIComponents.showNotification('Failed to copy to clipboard', 'error');
                }
            });
        });
    }
}

// Animation styles
const animationStyles = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }

    .spinner-icon {
        width: 40px;
        height: 40px;
        border: 4px solid #f3f3f3;
        border-top: 4px solid #3b82f6;
        border-radius: 50%;
        animation: spin 1s linear infinite;
        margin-bottom: 1rem;
    }

    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }

    .spinner-text {
        color: #64748b;
        font-weight: 500;
    }

    pre {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 6px;
        padding: 1rem;
        overflow-x: auto;
        font-size: 0.875rem;
        line-height: 1.5;
    }

    code {
        font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
    }
`;

// Inject animation styles
const styleSheet = document.createElement('style');
styleSheet.textContent = animationStyles;
document.head.appendChild(styleSheet);

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    EventHandlers.init();
    console.log('NumbersMadeEasy API JavaScript loaded successfully!');
});

// Export for use in other modules
window.NumbersMadeEasy = {
    APIUtils,
    UIComponents,
    EventHandlers,
    API_CONFIG
};
