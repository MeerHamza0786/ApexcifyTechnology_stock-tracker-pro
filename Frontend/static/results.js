/**
 * Stock Tracker - Results Page JavaScript
 * Handles charts, animations, and analysis on results page
 */

document.addEventListener('DOMContentLoaded', function() {
    initializeResultsPage();
});

function initializeResultsPage() {
    setupTabs();
    animateNumbers();
    calculateAnalysis();
    initializeChart();
    setupTableInteractions();
}

// ============================================
// Tab Navigation
// ============================================

function setupTabs() {
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    
    tabBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const targetTab = this.dataset.tab;
            
            // Remove active class from all
            tabBtns.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            // Add active class to clicked tab
            this.classList.add('active');
            const targetContent = document.getElementById(`${targetTab}-tab`);
            if (targetContent) {
                targetContent.classList.add('active');
                targetContent.style.display = 'block';
                
                // Initialize chart if allocation tab
                if (targetTab === 'allocation') {
                    setTimeout(() => initializeChart(), 100);
                }
            }
            
            // Hide inactive tabs
            tabContents.forEach(c => {
                if (c.id !== `${targetTab}-tab`) {
                    c.style.display = 'none';
                }
            });
        });
    });
}

// ============================================
// Number Animations
// ============================================

function animateNumbers() {
    const totalElement = document.getElementById('animated-total');
    if (!totalElement) return;
    
    const finalValue = parseFloat(totalElement.textContent.replace(/[$,]/g, ''));
    animateValue(totalElement, 0, finalValue, 2000, true);
}

function animateValue(element, start, end, duration, isCurrency = false) {
    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;
    
    const timer = setInterval(() => {
        current += increment;
        
        if ((increment > 0 && current >= end) || (increment < 0 && current <= end)) {
            current = end;
            clearInterval(timer);
        }
        
        if (isCurrency) {
            element.textContent = '$' + current.toLocaleString('en-US', {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            });
        } else {
            element.textContent = current.toFixed(2);
        }
    }, 16);
}

// ============================================
// Portfolio Analysis
// ============================================

function calculateAnalysis() {
    if (typeof portfolioData === 'undefined') return;
    
    const details = portfolioData.details;
    if (!details || details.length === 0) return;
    
    // Find largest and smallest positions
    const sortedByValue = [...details].sort((a, b) => b.value - a.value);
    const largest = sortedByValue[0];
    const smallest = sortedByValue[sortedByValue.length - 1];
    
    // Update DOM
    updateElement('largest-position', `$${largest.value.toLocaleString('en-US', {minimumFractionDigits: 2})}`);
    updateElement('largest-detail', `${largest.symbol} - ${largest.allocation.toFixed(2)}% of portfolio`);
    
    updateElement('smallest-position', `$${smallest.value.toLocaleString('en-US', {minimumFractionDigits: 2})}`);
    updateElement('smallest-detail', `${smallest.symbol} - ${smallest.allocation.toFixed(2)}% of portfolio`);
    
    // Calculate diversification score (0-100)
    const diversificationScore = calculateDiversificationScore(details);
    updateElement('diversification-score', diversificationScore.toFixed(0));
    
    // Calculate concentration (top 3 holdings)
    const top3Total = sortedByValue.slice(0, 3).reduce((sum, item) => sum + item.allocation, 0);
    updateElement('concentration', `${top3Total.toFixed(2)}%`);
}

function calculateDiversificationScore(details) {
    // Simple diversification score based on:
    // 1. Number of positions (max 20 points)
    // 2. Allocation distribution (max 80 points)
    
    const positionScore = Math.min(details.length * 4, 20);
    
    // Calculate standard deviation of allocations
    const allocations = details.map(d => d.allocation);
    const mean = allocations.reduce((a, b) => a + b, 0) / allocations.length;
    const variance = allocations.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / allocations.length;
    const stdDev = Math.sqrt(variance);
    
    // Lower std dev = better diversification (max 80 points)
    const distributionScore = Math.max(0, 80 - stdDev * 2);
    
    return positionScore + distributionScore;
}

function updateElement(id, value) {
    const element = document.getElementById(id);
    if (element) {
        element.textContent = value;
    }
}

// ============================================
// Chart Initialization
// ============================================

function initializeChart() {
    const canvas = document.getElementById('allocation-chart');
    if (!canvas || typeof portfolioData === 'undefined') return;
    
    // Check if chart already exists
    if (canvas.chart) {
        canvas.chart.destroy();
    }
    
    const ctx = canvas.getContext('2d');
    const details = portfolioData.details;
    
    // Prepare data
    const labels = details.map(d => d.symbol);
    const data = details.map(d => d.allocation);
    const colors = generateColors(details.length);
    
    // Create simple pie chart
    drawPieChart(ctx, canvas, labels, data, colors);
}

function generateColors(count) {
    const colors = [];
    for (let i = 0; i < count; i++) {
        const hue = (i * 360 / count);
        colors.push(`hsl(${hue}, 70%, 60%)`);
    }
    return colors;
}

function drawPieChart(ctx, canvas, labels, data, colors) {
    const centerX = canvas.width / 2;
    const centerY = canvas.height / 2;
    const radius = Math.min(centerX, centerY) - 40;
    
    let currentAngle = -Math.PI / 2;
    const total = data.reduce((a, b) => a + b, 0);
    
    // Draw slices
    data.forEach((value, index) => {
        const sliceAngle = (value / total) * 2 * Math.PI;
        
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, currentAngle, currentAngle + sliceAngle);
        ctx.lineTo(centerX, centerY);
        ctx.fillStyle = colors[index];
        ctx.fill();
        
        // Draw label if slice is large enough
        if (value > 5) {
            const labelAngle = currentAngle + sliceAngle / 2;
            const labelX = centerX + Math.cos(labelAngle) * (radius * 0.7);
            const labelY = centerY + Math.sin(labelAngle) * (radius * 0.7);
            
            ctx.fillStyle = '#ffffff';
            ctx.font = 'bold 14px Inter';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(labels[index], labelX, labelY);
        }
        
        currentAngle += sliceAngle;
    });
    
    // Draw center circle (donut effect)
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius * 0.5, 0, 2 * Math.PI);
    ctx.fillStyle = '#ffffff';
    ctx.fill();
    
    // Draw total in center
    ctx.fillStyle = '#1e293b';
    ctx.font = 'bold 20px Inter';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('Portfolio', centerX, centerY - 10);
    ctx.font = '14px Inter';
    ctx.fillText(`${portfolioData.count} positions`, centerX, centerY + 10);
}

// ============================================
// Table Interactions
// ============================================

function setupTableInteractions() {
    const rows = document.querySelectorAll('.results-table tbody tr');
    
    rows.forEach(row => {
        row.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.01)';
        });
        
        row.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });
}

function highlightRow(btn) {
    const row = btn.closest('tr');
    
    row.classList.toggle('highlighted');
    
    if (row.classList.contains('highlighted')) {
        btn.textContent = '✓';
    } else {
        btn.textContent = '⭐';
    }
}

// ============================================
// Export & Share Functions
// ============================================

function printReport() {
    window.print();
}

function sharePortfolio() {
    if (typeof portfolioData === 'undefined') return;
    
    const shareText = `My Stock Portfolio: ${portfolioData.count} positions worth $${portfolioData.total.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;
    
    if (navigator.share) {
        navigator.share({
            title: 'Stock Portfolio',
            text: shareText,
            url: window.location.href
        }).catch(err => console.log('Share failed:', err));
    } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(shareText).then(() => {
            showNotification('Portfolio summary copied to clipboard!', 'success');
        }).catch(() => {
            showNotification('Failed to copy to clipboard', 'error');
        });
    }
}

function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <span class="notification-icon">
            ${type === 'success' ? '✓' : type === 'error' ? '⚠' : 'ℹ'}
        </span>
        <span>${message}</span>
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.classList.add('show');
    }, 10);
    
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// ============================================
// Resize handler for chart
// ============================================

window.addEventListener('resize', debounce(function() {
    const canvas = document.getElementById('allocation-chart');
    const allocationTab = document.getElementById('allocation-tab');
    
    if (canvas && allocationTab && allocationTab.classList.contains('active')) {
        initializeChart();
    }
}, 250));

function debounce(func, wait) {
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

// Make functions globally available
window.highlightRow = highlightRow;
window.printReport = printReport;
window.sharePortfolio = sharePortfolio;