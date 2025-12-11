/**
 * Stock Tracker - Main Application JavaScript
 * Handles form interactions, validation, and dynamic features
 */

// Initialize on DOM load
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    setupFormHandlers();
    setupStockSearch();
    setupSectorFilter();
    setupStockAddButtons();
    calculateStockStats();
    setupRealTimeValidation();
    loadSavedData();
}

// ============================================
// Form Handlers
// ============================================

function setupFormHandlers() {
    const form = document.getElementById('stock-form');
    const calculateBtn = document.getElementById('calculate-btn');
    const clearBtn = document.getElementById('clear-btn');
    const sampleBtn = document.getElementById('sample-btn');
    
    if (form) {
        form.addEventListener('submit', handleFormSubmit);
    }
    
    if (clearBtn) {
        clearBtn.addEventListener('click', handleClear);
    }
    
    if (sampleBtn) {
        sampleBtn.addEventListener('click', loadSampleData);
    }
}

function handleFormSubmit(e) {
    const btn = document.getElementById('calculate-btn');
    const btnText = btn.querySelector('.btn-icon').nextSibling;
    const loader = btn.querySelector('.btn-loader');
    
    // Show loading state
    btn.disabled = true;
    if (loader) {
        loader.style.display = 'inline-block';
    }
    
    // Save to localStorage
    const stocksInput = document.getElementById('stocks').value;
    localStorage.setItem('lastStockInput', stocksInput);
}

function handleClear() {
    const textarea = document.getElementById('stocks');
    const statusDiv = document.getElementById('input-status');
    
    textarea.value = '';
    textarea.focus();
    
    if (statusDiv) {
        statusDiv.innerHTML = '';
        statusDiv.className = 'input-status';
    }
    
    // Clear animation
    textarea.style.transform = 'scale(0.98)';
    setTimeout(() => {
        textarea.style.transform = 'scale(1)';
    }, 100);
}

function loadSampleData() {
    const sampleInputs = [
        'AAPL:10, TSLA:5, MSFT:7',
        'GOOGL:3, AMZN:4, META:2, NVDA:1',
        'JPM:15, BAC:20, V:8',
        'NFLX:6, DIS:12, SPOT:10'
    ];
    
    const randomSample = sampleInputs[Math.floor(Math.random() * sampleInputs.length)];
    const textarea = document.getElementById('stocks');
    
    // Animated typing effect
    textarea.value = '';
    let i = 0;
    const typingInterval = setInterval(() => {
        if (i < randomSample.length) {
            textarea.value += randomSample.charAt(i);
            i++;
        } else {
            clearInterval(typingInterval);
            validateInput(textarea.value);
        }
    }, 30);
}

// ============================================
// Real-time Validation
// ============================================

function setupRealTimeValidation() {
    const textarea = document.getElementById('stocks');
    
    if (textarea) {
        let validationTimeout;
        
        textarea.addEventListener('input', function() {
            clearTimeout(validationTimeout);
            validationTimeout = setTimeout(() => {
                validateInput(this.value);
            }, 500);
        });
    }
}

function validateInput(input) {
    const statusDiv = document.getElementById('input-status');
    
    if (!input.trim()) {
        statusDiv.innerHTML = '';
        statusDiv.className = 'input-status';
        return;
    }
    
    // Parse input
    const pattern = /([A-Z]{1,5})\s*:\s*(\d+(?:\.\d+)?)/gi;
    const matches = [...input.matchAll(pattern)];
    
    if (matches.length === 0) {
        statusDiv.innerHTML = '<span class="status-error">⚠️ No valid entries found</span>';
        statusDiv.className = 'input-status error';
        return;
    }
    
    // Validate entries
    let validCount = 0;
    let totalValue = 0;
    const errors = [];
    
    matches.forEach(match => {
        const symbol = match[1].toUpperCase();
        const quantity = parseFloat(match[2]);
        
        // Check if stock exists (basic validation)
        const stockItem = document.querySelector(`[data-symbol="${symbol}"]`);
        
        if (!stockItem) {
            errors.push(`${symbol} not found`);
        } else {
            validCount++;
            const price = parseFloat(stockItem.dataset.price);
            totalValue += price * quantity;
        }
    });
    
    // Display status
    if (errors.length > 0) {
        statusDiv.innerHTML = `<span class="status-warning">⚠️ ${validCount} valid, ${errors.length} invalid</span>`;
        statusDiv.className = 'input-status warning';
    } else {
        statusDiv.innerHTML = `<span class="status-success">✓ ${validCount} stocks • Est. value: $${totalValue.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}</span>`;
        statusDiv.className = 'input-status success';
    }
}

// ============================================
// Stock Search & Filter
// ============================================

function setupStockSearch() {
    const searchInput = document.getElementById('stock-search');
    const stocksGrid = document.getElementById('stocks-grid');
    const noResults = document.getElementById('no-results');
    
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const query = this.value.toLowerCase();
            const stockItems = stocksGrid.querySelectorAll('.stock-item');
            let visibleCount = 0;
            
            stockItems.forEach(item => {
                const symbol = item.dataset.symbol.toLowerCase();
                const name = item.dataset.name.toLowerCase();
                const sector = item.dataset.sector.toLowerCase();
                
                if (symbol.includes(query) || name.includes(query) || sector.includes(query)) {
                    item.style.display = '';
                    visibleCount++;
                } else {
                    item.style.display = 'none';
                }
            });
            
            if (noResults) {
                noResults.style.display = visibleCount === 0 ? 'block' : 'none';
            }
        });
    }
}

function setupSectorFilter() {
    const stocksGrid = document.getElementById('stocks-grid');
    const sectorFilter = document.getElementById('sector-filter');
    
    if (!stocksGrid || !sectorFilter) return;
    
    // Get unique sectors
    const sectors = new Set();
    stocksGrid.querySelectorAll('.stock-item').forEach(item => {
        sectors.add(item.dataset.sector);
    });
    
    // Create filter buttons
    sectors.forEach(sector => {
        const btn = document.createElement('button');
        btn.className = 'sector-btn';
        btn.textContent = sector;
        btn.dataset.sector = sector;
        btn.addEventListener('click', filterBySector);
        sectorFilter.appendChild(btn);
    });
}

function filterBySector(e) {
    const sector = e.target.dataset.sector;
    const stocksGrid = document.getElementById('stocks-grid');
    const sectorBtns = document.querySelectorAll('.sector-btn');
    
    // Update active button
    sectorBtns.forEach(btn => btn.classList.remove('active'));
    e.target.classList.add('active');
    
    // Filter stocks
    const stockItems = stocksGrid.querySelectorAll('.stock-item');
    stockItems.forEach(item => {
        if (sector === 'all' || item.dataset.sector === sector) {
            item.style.display = '';
        } else {
            item.style.display = 'none';
        }
    });
}

// ============================================
// Quick Add Functionality
// ============================================

function setupStockAddButtons() {
    const addButtons = document.querySelectorAll('.stock-add-btn');
    
    addButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const symbol = this.dataset.symbol;
            const textarea = document.getElementById('stocks');
            
            // Prompt for quantity
            const quantity = prompt(`Enter quantity for ${symbol}:`, '10');
            
            if (quantity && !isNaN(quantity) && parseFloat(quantity) > 0) {
                const currentValue = textarea.value.trim();
                const newEntry = `${symbol}:${quantity}`;
                
                if (currentValue) {
                    textarea.value = currentValue + ', ' + newEntry;
                } else {
                    textarea.value = newEntry;
                }
                
                // Visual feedback
                this.classList.add('added');
                this.innerHTML = '<span>✓</span>';
                
                setTimeout(() => {
                    this.classList.remove('added');
                    this.innerHTML = '<span>+</span>';
                }, 2000);
                
                validateInput(textarea.value);
            }
        });
    });
}

// ============================================
// Statistics Calculation
// ============================================

function calculateStockStats() {
    const stockItems = document.querySelectorAll('.stock-item');
    const sectors = new Set();
    let totalPrice = 0;
    
    stockItems.forEach(item => {
        sectors.add(item.dataset.sector);
        totalPrice += parseFloat(item.dataset.price);
    });
    
    const avgPrice = totalPrice / stockItems.length;
    
    // Update stats with animation
    animateValue('sector-count', 0, sectors.size, 1000);
    animateValue('avg-price', 0, avgPrice, 1000, '$');
}

function animateValue(id, start, end, duration, prefix = '') {
    const element = document.getElementById(id);
    if (!element) return;
    
    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;
    
    const timer = setInterval(() => {
        current += increment;
        if ((increment > 0 && current >= end) || (increment < 0 && current <= end)) {
            current = end;
            clearInterval(timer);
        }
        
        if (prefix === '$') {
            element.textContent = prefix + current.toFixed(2);
        } else {
            element.textContent = Math.round(current);
        }
    }, 16);
}

// ============================================
// Local Storage
// ============================================

function loadSavedData() {
    const savedInput = localStorage.getItem('lastStockInput');
    
    if (savedInput && confirm('Do you want to load your last stock input?')) {
        const textarea = document.getElementById('stocks');
        textarea.value = savedInput;
        validateInput(savedInput);
    }
}

// ============================================
// Flash Message Auto-dismiss
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    const flashMessages = document.querySelectorAll('.flash-message');
    
    flashMessages.forEach(function(msg) {
        setTimeout(function() {
            msg.style.opacity = '0';
            msg.style.transform = 'translateY(-10px)';
            setTimeout(function() {
                msg.remove();
            }, 300);
        }, 5000);
    });
});

// ============================================
// Utility Functions
// ============================================

function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.classList.add('show');
    }, 10);
    
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Smooth scroll to top
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Export for other scripts
window.StockTracker = {
    validateInput,
    showNotification,
    scrollToTop
};