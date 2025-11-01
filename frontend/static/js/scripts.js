// API Configuration
const API_BASE_URL = '/api/v1';

// Utility Functions
async function apiCall(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        
        if (!response.ok) {
            throw new Error(`API Error: ${response.status} ${response.statusText}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('API Call Error:', error);
        throw error;
    }
}

// Format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// Format number
function formatNumber(num) {
    return new Intl.NumberFormat('en-US').format(num);
}

// Show loading spinner
function showLoading(element) {
    element.innerHTML = '<div class="spinner"></div>';
}

// Show error message
function showError(element, message) {
    element.innerHTML = `<div class="alert alert-danger"><i class="fas fa-exclamation-circle"></i> ${message}</div>`;
}

// Dashboard Functions
async function loadDashboardData() {
    try {
        const kpis = await apiCall('/analytics/kpis');
        updateKPICards(kpis);
        
        const products = await apiCall('/inventory/products');
        updateProductTable(products);
        
        const lowStock = await apiCall('/inventory/low-stock');
        updateLowStockAlert(lowStock);
    } catch (error) {
        console.error('Error loading dashboard data:', error);
        showError(document.getElementById('dashboard-content'), 'Failed to load dashboard data');
    }
}

function updateKPICards(kpis) {
    const revenueCard = document.getElementById('revenue-stat');
    const unitsCard = document.getElementById('units-stat');
    const inventoryCard = document.getElementById('inventory-stat');
    const riskCard = document.getElementById('risk-stat');
    
    if (revenueCard) {
        revenueCard.innerHTML = `
            <div class="stat-card-header">
                <span class="stat-label">Total Revenue</span>
                <div class="stat-icon primary"><i class="fas fa-dollar-sign"></i></div>
            </div>
            <div class="stat-value">${formatCurrency(kpis.revenue?.total || 0)}</div>
            <div class="stat-change positive">+12.5% from last month</div>
        `;
    }
    
    if (unitsCard) {
        unitsCard.innerHTML = `
            <div class="stat-card-header">
                <span class="stat-label">Units Sold</span>
                <div class="stat-icon success"><i class="fas fa-box"></i></div>
            </div>
            <div class="stat-value">${formatNumber(kpis.revenue?.units_sold || 0)}</div>
            <div class="stat-change positive">+8.3% from last month</div>
        `;
    }
    
    if (inventoryCard) {
        inventoryCard.innerHTML = `
            <div class="stat-card-header">
                <span class="stat-label">Inventory Value</span>
                <div class="stat-icon warning"><i class="fas fa-warehouse"></i></div>
            </div>
            <div class="stat-value">${formatCurrency(kpis.inventory?.total_value || 0)}</div>
            <div class="stat-change negative">-3.2% from last month</div>
        `;
    }
    
    if (riskCard) {
        riskCard.innerHTML = `
            <div class="stat-card-header">
                <span class="stat-label">Stockout Risk</span>
                <div class="stat-icon danger"><i class="fas fa-exclamation-triangle"></i></div>
            </div>
            <div class="stat-value">${kpis.inventory?.stockout_risk || '0%'}</div>
            <div class="stat-change">${kpis.inventory?.critical_items || 0} critical items</div>
        `;
    }
}

function updateProductTable(products) {
    const tableBody = document.getElementById('products-table-body');
    if (!tableBody) return;
    
    if (products.length === 0) {
        tableBody.innerHTML = '<tr><td colspan="6" style="text-align: center;">No products found</td></tr>';
        return;
    }
    
    tableBody.innerHTML = products.slice(0, 10).map(product => `
        <tr>
            <td>${product.name || 'Unknown'}</td>
            <td><span class="badge badge-info">${product.category || 'N/A'}</span></td>
            <td>${product.stock_quantity || 0}</td>
            <td>${product.reorder_point || 0}</td>
            <td>${formatCurrency(product.unit_cost || 0)}</td>
            <td>${formatCurrency(product.selling_price || 0)}</td>
        </tr>
    `).join('');
}

function updateLowStockAlert(lowStock) {
    const alertDiv = document.getElementById('low-stock-alert');
    if (!alertDiv) return;
    
    if (lowStock.count > 0) {
        alertDiv.innerHTML = `
            <div class="alert alert-warning">
                <i class="fas fa-exclamation-triangle"></i>
                <strong>Warning:</strong> ${lowStock.count} products are below reorder point and need restocking.
            </div>
        `;
    } else {
        alertDiv.innerHTML = `
            <div class="alert alert-success">
                <i class="fas fa-check-circle"></i>
                <strong>All good:</strong> No products are currently below reorder point.
            </div>
        `;
    }
}

// Inventory Functions
async function loadInventoryData() {
    try {
        const products = await apiCall('/inventory/products');
        displayInventoryTable(products);
        
        const lowStock = await apiCall('/inventory/low-stock');
        displayLowStockProducts(lowStock);
    } catch (error) {
        console.error('Error loading inventory data:', error);
        showError(document.getElementById('inventory-content'), 'Failed to load inventory data');
    }
}

function displayInventoryTable(products) {
    const tableBody = document.getElementById('inventory-table-body');
    if (!tableBody) return;
    
    if (products.length === 0) {
        tableBody.innerHTML = '<tr><td colspan="7" style="text-align: center;">No inventory data found</td></tr>';
        return;
    }
    
    tableBody.innerHTML = products.map(product => {
        const stockStatus = product.stock_quantity <= product.reorder_point ? 'danger' : 
                           product.stock_quantity <= product.reorder_point * 1.5 ? 'warning' : 'success';
        return `
        <tr>
            <td>${product.name || 'Unknown'}</td>
            <td><span class="badge badge-info">${product.category || 'N/A'}</span></td>
            <td><span class="badge badge-${stockStatus}">${product.stock_quantity || 0}</span></td>
            <td>${product.reorder_point || 0}</td>
            <td>${formatCurrency(product.unit_cost || 0)}</td>
            <td>${formatCurrency(product.selling_price || 0)}</td>
            <td>
                <button class="btn btn-secondary btn-sm" onclick="updateStock('${product.id}')">
                    <i class="fas fa-edit"></i> Update
                </button>
            </td>
        </tr>
    `;
    }).join('');
}

function displayLowStockProducts(lowStock) {
    const container = document.getElementById('low-stock-products');
    if (!container) return;
    
    if (lowStock.count === 0) {
        container.innerHTML = '<p>No products with low stock levels.</p>';
        return;
    }
    
    container.innerHTML = lowStock.products.map(product => `
        <div class="card">
            <h4>${product.name}</h4>
            <p><strong>Current Stock:</strong> ${product.stock_quantity}</p>
            <p><strong>Reorder Point:</strong> ${product.reorder_point}</p>
            <p><strong>Category:</strong> ${product.category}</p>
        </div>
    `).join('');
}

// Forecast Functions
async function generateForecast() {
    const query = document.getElementById('forecast-query')?.value || 
                  'What is the demand forecast for the next 30 days?';
    
    const resultDiv = document.getElementById('forecast-result');
    if (!resultDiv) return;
    
    showLoading(resultDiv);
    
    try {
        const result = await apiCall('/agents/forecast', {
            method: 'POST',
            body: JSON.stringify({ query: query })
        });
        
        displayForecastResult(result);
    } catch (error) {
        showError(resultDiv, 'Failed to generate forecast');
    }
}

function displayForecastResult(result) {
    const resultDiv = document.getElementById('forecast-result');
    if (!resultDiv) return;
    
    let html = `<div class="alert alert-info"><i class="fas fa-info-circle"></i> ${result.analysis || result.response || 'Forecast generated'}</div>`;
    
    if (result.forecast_data && !result.forecast_data.error) {
        const data = result.forecast_data;
        html += `
            <div class="card">
                <h3>Forecast Summary</h3>
                <div class="grid-3">
                    <div>
                        <strong>Forecast Period:</strong> ${data.forecast_period || 'N/A'}
                    </div>
                    <div>
                        <strong>Trend:</strong> <span class="badge badge-${data.trend === 'increasing' ? 'success' : 'warning'}">${data.trend || 'N/A'}</span>
                    </div>
                    <div>
                        <strong>Avg Daily Demand:</strong> ${data.average_daily_demand || 0}
                    </div>
                </div>
            </div>
        `;
        
        if (data.predictions && data.predictions.length > 0) {
            html += '<div class="card"><h3>Predictions</h3><div class="chart-container"><canvas id="forecast-chart"></canvas></div></div>';
        }
    }
    
    if (result.recommendations && result.recommendations.length > 0) {
        html += '<div class="card"><h3>Recommendations</h3><ul>';
        result.recommendations.forEach(rec => {
            html += `<li>${rec}</li>`;
        });
        html += '</ul></div>';
    }
    
    resultDiv.innerHTML = html;
    
    // Draw chart if predictions exist
    if (result.forecast_data?.predictions) {
        drawForecastChart(result.forecast_data.predictions);
    }
}

function drawForecastChart(predictions) {
    const ctx = document.getElementById('forecast-chart');
    if (!ctx) return;
    
    const labels = predictions.map(p => new Date(p.date).toLocaleDateString());
    const data = predictions.map(p => p.predicted_demand);
    const lower = predictions.map(p => p.lower_bound || 0);
    const upper = predictions.map(p => p.upper_bound || 0);
    
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Predicted Demand',
                    data: data,
                    borderColor: 'rgb(37, 99, 235)',
                    backgroundColor: 'rgba(37, 99, 235, 0.1)',
                    tension: 0.4
                },
                {
                    label: 'Lower Bound',
                    data: lower,
                    borderColor: 'rgb(239, 68, 68)',
                    borderDash: [5, 5],
                    fill: false
                },
                {
                    label: 'Upper Bound',
                    data: upper,
                    borderColor: 'rgb(16, 185, 129)',
                    borderDash: [5, 5],
                    fill: false
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top',
                },
                title: {
                    display: true,
                    text: 'Demand Forecast'
                }
            }
        }
    });
}

// Procurement Functions
async function loadProcurementData() {
    const query = document.getElementById('procurement-query')?.value || 
                  'Generate purchase orders for low stock items';
    
    const resultDiv = document.getElementById('procurement-result');
    if (!resultDiv) return;
    
    showLoading(resultDiv);
    
    try {
        const result = await apiCall('/agents/procure', {
            method: 'POST',
            body: JSON.stringify({ query: query })
        });
        
        displayProcurementResult(result);
    } catch (error) {
        showError(resultDiv, 'Failed to process procurement');
    }
}

function displayProcurementResult(result) {
    const resultDiv = document.getElementById('procurement-result');
    if (!resultDiv) return;
    
    let html = `<div class="alert alert-info"><i class="fas fa-info-circle"></i> ${result.analysis || result.response || 'Procurement processed'}</div>`;
    
    if (result.procurement_plan) {
        const plan = result.procurement_plan;
        html += `
            <div class="card">
                <h3>Procurement Plan</h3>
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-label">Products to Order</div>
                        <div class="stat-value">${plan.total_products || 0}</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Available Suppliers</div>
                        <div class="stat-value">${plan.total_suppliers || 0}</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Estimated Cost</div>
                        <div class="stat-value">${formatCurrency(plan.estimated_cost || 0)}</div>
                    </div>
                </div>
            </div>
        `;
        
        if (plan.priority_orders && plan.priority_orders.length > 0) {
            html += '<div class="card"><h3>Priority Orders</h3><table><thead><tr><th>Product</th><th>Current Stock</th><th>Order Quantity</th><th>Urgency</th></tr></thead><tbody>';
            plan.priority_orders.forEach(order => {
                html += `<tr>
                    <td>${order.product_name}</td>
                    <td>${order.current_stock}</td>
                    <td>${order.order_quantity}</td>
                    <td><span class="badge badge-${order.urgency === 'high' ? 'danger' : 'warning'}">${order.urgency}</span></td>
                </tr>`;
            });
            html += '</tbody></table></div>';
        }
    }
    
    if (result.purchase_orders && result.purchase_orders.length > 0) {
        html += '<div class="card"><h3>Generated Purchase Orders</h3><div class="table-container"><table><thead><tr><th>Product ID</th><th>Supplier ID</th><th>Quantity</th><th>Unit Price</th><th>Total Cost</th><th>Expected Delivery</th></tr></thead><tbody>';
        result.purchase_orders.forEach(order => {
            html += `<tr>
                <td>${order.product_id}</td>
                <td>${order.supplier_id}</td>
                <td>${order.quantity}</td>
                <td>${formatCurrency(order.unit_price)}</td>
                <td>${formatCurrency(order.total_cost)}</td>
                <td>${new Date(order.expected_delivery).toLocaleDateString()}</td>
            </tr>`;
        });
        html += '</tbody></table></div></div>';
    }
    
    resultDiv.innerHTML = html;
}

// Logistics Functions
async function loadLogisticsData() {
    const query = document.getElementById('logistics-query')?.value || 
                  'Optimize delivery routes for today';
    
    const resultDiv = document.getElementById('logistics-result');
    if (!resultDiv) return;
    
    showLoading(resultDiv);
    
    try {
        const result = await apiCall('/agents/route', {
            method: 'POST',
            body: JSON.stringify({ query: query })
        });
        
        displayLogisticsResult(result);
    } catch (error) {
        showError(resultDiv, 'Failed to optimize logistics');
    }
}

function displayLogisticsResult(result) {
    const resultDiv = document.getElementById('logistics-result');
    if (!resultDiv) return;
    
    let html = `<div class="alert alert-info"><i class="fas fa-info-circle"></i> ${result.analysis || result.response || 'Logistics optimized'}</div>`;
    
    if (result.routing_plan) {
        const plan = result.routing_plan;
        html += `
            <div class="card">
                <h3>Optimization Results</h3>
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-label">Cost Savings</div>
                        <div class="stat-value">${plan.cost_savings || 'N/A'}</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Delivery Improvement</div>
                        <div class="stat-value">${plan.delivery_improvement || 'N/A'}</div>
                    </div>
                </div>
            </div>
        `;
        
        if (plan.optimal_routes && plan.optimal_routes.length > 0) {
            html += '<div class="card"><h3>Optimal Routes</h3>';
            plan.optimal_routes.forEach(route => {
                html += `
                    <div class="card" style="margin-bottom: 1rem;">
                        <h4>Route ${route.route_id} - <span class="badge badge-${route.priority === 'high' ? 'danger' : 'warning'}">${route.priority}</span></h4>
                        <p><strong>Origin:</strong> ${route.origin}</p>
                        <p><strong>Destinations:</strong> ${route.destinations?.join(', ') || 'N/A'}</p>
                        <p><strong>Estimated Time:</strong> ${route.estimated_time}</p>
                        <p><strong>Distance:</strong> ${route.distance}</p>
                    </div>
                `;
            });
            html += '</div>';
        }
    }
    
    if (result.recommendations && result.recommendations.length > 0) {
        html += '<div class="card"><h3>Recommendations</h3><ul>';
        result.recommendations.forEach(rec => {
            html += `<li>${rec}</li>`;
        });
        html += '</ul></div>';
    }
    
    resultDiv.innerHTML = html;
}

// Chat Functions
let chatMessages = [];

async function sendChatMessage() {
    const input = document.getElementById('chat-input');
    const message = input?.value.trim();
    
    if (!message) return;
    
    // Add user message
    addChatMessage('user', message);
    input.value = '';
    
    // Show loading
    const loadingId = addChatMessage('assistant', 'Thinking...', true);
    
    try {
        const result = await apiCall('/agents/query', {
            method: 'POST',
            body: JSON.stringify({ query: message })
        });
        
        // Remove loading message
        const loadingMsg = document.getElementById(`msg-${loadingId}`);
        if (loadingMsg) loadingMsg.remove();
        
        // Add assistant response
        addChatMessage('assistant', result.response || 'No response received');
        
        // Show recommendations if any
        if (result.recommendations && result.recommendations.length > 0) {
            const recommendations = result.recommendations.map(r => `• ${r}`).join('\n');
            addChatMessage('assistant', `Recommendations:\n${recommendations}`);
        }
    } catch (error) {
        const loadingMsg = document.getElementById(`msg-${loadingId}`);
        if (loadingMsg) loadingMsg.remove();
        addChatMessage('assistant', 'Sorry, I encountered an error. Please try again.');
    }
}

function addChatMessage(role, content, isLoading = false) {
    const messagesContainer = document.getElementById('chat-messages');
    if (!messagesContainer) return;
    
    const messageId = Date.now() + Math.random();
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${role}`;
    messageDiv.id = `msg-${messageId}`;
    
    const icon = role === 'user' ? 'fa-user' : 'fa-robot';
    const avatarBg = role === 'user' ? 'primary' : 'background';
    
    messageDiv.innerHTML = `
        <div class="chat-avatar ${avatarBg}">
            <i class="fas ${icon}"></i>
        </div>
        <div class="chat-content">
            ${isLoading ? '<div class="spinner"></div>' : content.replace(/\n/g, '<br>')}
        </div>
    `;
    
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    
    return messageId;
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    // Load dashboard if on dashboard page
    if (document.getElementById('dashboard-content')) {
        loadDashboardData();
    }
    
    // Load inventory if on inventory page
    if (document.getElementById('inventory-content')) {
        loadInventoryData();
    }
    
    // Setup chat input
    const chatInput = document.getElementById('chat-input');
    if (chatInput) {
        chatInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendChatMessage();
            }
        });
    }
    
    const chatSendBtn = document.getElementById('chat-send');
    if (chatSendBtn) {
        chatSendBtn.addEventListener('click', sendChatMessage);
    }
});

