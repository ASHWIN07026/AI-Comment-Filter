// ===== Admin API Configuration =====
const API_URL = `${window.location.protocol}//${window.location.host}/api`;
let adminToken = localStorage.getItem('adminToken');

// ===== Check Admin Authentication =====
document.addEventListener('DOMContentLoaded', function() {
    if (adminToken) {
        showAdminDashboard();
        loadAdminAnalytics();
        loadPendingComments();
        loadCommentHistory();
    } else {
        showLoginSection();
    }
});

// ===== Admin Login =====
async function adminLogin() {
    const username = document.getElementById('adminUsername').value;
    const password = document.getElementById('adminPassword').value;

    if (!username || !password) {
        alert('Please enter username and password');
        return;
    }

    try {
        const response = await fetch(`${API_URL}/admin/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        });

        const data = await response.json();

        if (!response.ok) {
            alert('Login failed: ' + (data.error || 'Invalid credentials'));
            return;
        }

        adminToken = data.token;
        localStorage.setItem('adminToken', adminToken);
        
        showAdminDashboard();
        loadAdminAnalytics();
        loadPendingComments();
        loadCommentHistory();

    } catch (error) {
        console.error('Login error:', error);
        alert('Login failed: ' + error.message);
    }
}

// ===== Admin Logout =====
function adminLogout() {
    if (confirm('Are you sure you want to logout?')) {
        adminToken = null;
        localStorage.removeItem('adminToken');
        showLoginSection();
    }
}

// ===== Show Login Section =====
function showLoginSection() {
    document.getElementById('loginSection').classList.remove('hidden');
    document.getElementById('adminDashboard').classList.add('hidden');
}

// ===== Show Admin Dashboard =====
function showAdminDashboard() {
    document.getElementById('loginSection').classList.add('hidden');
    document.getElementById('adminDashboard').classList.remove('hidden');
}

// ===== Load Admin Analytics =====
async function loadAdminAnalytics() {
    try {
        const response = await fetch(`${API_URL}/admin/analytics`, {
            headers: {
                'Authorization': 'Basic ' + btoa('admin:admin123')
            }
        });

        const data = await response.json();

        document.getElementById('adminTotalComments').textContent = data.total_comments;
        document.getElementById('adminPendingReview').textContent = data.by_status.pending_review;
        document.getElementById('adminApproved').textContent = data.by_status.approved;
        document.getElementById('adminRejected').textContent = data.by_status.rejected;
        document.getElementById('adminAvgConfidence').textContent = Math.round(data.average_confidence * 100) + '%';
        document.getElementById('adminModerationCount').textContent = data.moderation_actions_count;

    } catch (error) {
        console.error('Error loading analytics:', error);
    }
}

// ===== Load Pending Comments =====
async function loadPendingComments() {
    try {
        const response = await fetch(`${API_URL}/admin/pending-review?limit=50`, {
            headers: {
                'Authorization': 'Basic ' + btoa('admin:admin123')
            }
        });

        const data = await response.json();
        const container = document.getElementById('pendingCommentsContainer');
        container.innerHTML = '';

        if (data.comments.length === 0) {
            container.innerHTML = '<p style="text-align: center; color: #999;">No pending comments</p>';
            return;
        }

        data.comments.forEach(comment => {
            const item = createCommentItem(comment);
            container.appendChild(item);
        });

    } catch (error) {
        console.error('Error loading pending comments:', error);
    }
}

// ===== Load Comment History =====
async function loadCommentHistory() {
    try {
        const status = document.getElementById('statusFilter').value;
        const params = new URLSearchParams({ page: 1, per_page: 50 });
        if (status) params.append('status', status);

        const response = await fetch(`${API_URL}/comments/history?${params}`, {
            headers: {
                'Authorization': 'Basic ' + btoa('admin:admin123')
            }
        });

        const data = await response.json();
        const container = document.getElementById('historyContainer');
        container.innerHTML = '';

        if (data.comments.length === 0) {
            container.innerHTML = '<p style="text-align: center; color: #999;">No comments found</p>';
            return;
        }

        data.comments.forEach(comment => {
            const item = createCommentItem(comment, false);
            container.appendChild(item);
        });

    } catch (error) {
        console.error('Error loading comment history:', error);
    }
}

// ===== Create Comment Item =====
function createCommentItem(comment, showActions = true) {
    const item = document.createElement('div');
    item.className = 'comment-item ' + (comment.is_toxic ? 'toxic' : '');

    const confidence = Math.round(comment.confidence * 100);
    
    let actionsHTML = '';
    if (showActions) {
        actionsHTML = `
            <div class="comment-actions">
                <button class="btn btn-small" style="background: #22c55e; color: white;" onclick="moderateComment(${comment.id}, 'approve')">✓ Approve</button>
                <button class="btn btn-small" style="background: #ef4444; color: white;" onclick="moderateComment(${comment.id}, 'reject')">✗ Reject</button>
                <button class="btn btn-small" onclick="moderateComment(${comment.id}, 'flag')">🚩 Flag</button>
            </div>
        `;
    }

    item.innerHTML = `
        <div class="comment-header">
            <strong>ID: ${comment.id} | User: ${comment.user_id}</strong>
            <span class="level-badge ${comment.toxicity_level === 'moderate' ? 'moderate' : comment.toxicity_level === 'high' ? 'high' : ''}">
                ${comment.toxicity_level.toUpperCase()} (${confidence}%)
            </span>
        </div>
        <p class="comment-text">"${truncateText(comment.text, 150)}"</p>
        <div class="comment-meta">
            <strong>Status:</strong> ${comment.status} | <strong>Posted:</strong> ${new Date(comment.timestamp).toLocaleString()}
        </div>
        ${actionsHTML}
    `;

    return item;
}

// ===== Truncate Text =====
function truncateText(text, maxLength) {
    if (text.length > maxLength) {
        return text.substring(0, maxLength) + '...';
    }
    return text;
}

// ===== Moderate Comment =====
async function moderateComment(commentId, action) {
    const reasonPrompt = action === 'reject' ? 'Enter rejection reason:' : 'Enter reason (optional):';
    const reason = prompt(reasonPrompt, '');

    if (reason === null) return;

    try {
        const response = await fetch(`${API_URL}/admin/moderate/${commentId}`, {
            method: 'POST',
            headers: {
                'Authorization': 'Basic ' + btoa('admin:admin123'),
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                action: action,
                reason: reason
            })
        });

        const data = await response.json();

        if (!response.ok) {
            alert('Error: ' + (data.error || 'Unknown error'));
            return;
        }

        alert(data.message);
        loadPendingComments();
        loadAdminAnalytics();

    } catch (error) {
        console.error('Error moderating comment:', error);
        alert('Failed to moderate comment: ' + error.message);
    }
}

// ===== Train Model =====
async function trainModel() {
    const input = document.getElementById('trainingDataInput').value.trim();

    if (!input) {
        alert('Please enter training data');
        return;
    }

    try {
        const trainingData = JSON.parse(input);
        
        if (!Array.isArray(trainingData)) {
            alert('Training data must be a JSON array');
            return;
        }

        const statusDiv = document.getElementById('trainingStatus');
        statusDiv.textContent = 'Training model...';
        statusDiv.classList.remove('hidden');

        const response = await fetch(`${API_URL}/admin/train-model`, {
            method: 'POST',
            headers: {
                'Authorization': 'Basic ' + btoa('admin:admin123'),
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                training_data: trainingData
            })
        });

        const data = await response.json();

        if (!response.ok) {
            alert('Error: ' + (data.error || 'Training failed'));
            statusDiv.classList.add('hidden');
            return;
        }

        statusDiv.textContent = '✓ ' + data.message;
        statusDiv.style.color = '#22c55e';
        setTimeout(() => statusDiv.classList.add('hidden'), 3000);

        alert('Model trained successfully with ' + data.samples_trained + ' samples');

    } catch (error) {
        alert('Error: ' + error.message);
    }
}

// ===== Auto-refresh analytics =====
setInterval(function() {
    if (adminToken) {
        loadAdminAnalytics();
        loadPendingComments();
    }
}, 15000);  // Refresh every 15 seconds
