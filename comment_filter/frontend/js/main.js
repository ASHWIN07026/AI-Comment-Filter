// ===== API Configuration =====
const API_URL = `${window.location.protocol}//${window.location.host}/api`;

// ===== Filter Comment Function =====
async function filterComment() {
    const text = document.getElementById('commentInput').value.trim();
    const userId = document.getElementById('userId').value.trim();

    if (!text) {
        alert('Please enter a comment to analyze');
        return;
    }

    try {
        const response = await fetch(`${API_URL}/comments/filter`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                text: text,
                user_id: userId || 'anonymous'
            })
        });

        if (!response.ok) {
            const errorText = await response.text();
            console.error('Response status:', response.status, 'Body:', errorText);
            alert('Error: Server returned ' + response.status);
            return;
        }

        const data = await response.json();
        displayResult(data);
        loadStats();

    } catch (error) {
        console.error('Fetch error:', error);
        alert('Failed to analyze comment: ' + error.message + '\nCheck browser console for details.');
    }
}

// ===== Display Result =====
function displayResult(data) {
    const container = document.getElementById('resultContainer');
    const statusBadge = document.getElementById('resultStatus');
    const toxicityBadge = document.getElementById('resultToxicity');
    const confidenceText = document.getElementById('confidenceText');
    const confidenceBar = document.getElementById('confidenceBar');
    const message = document.getElementById('resultMessage');

    // Update status
    statusBadge.textContent = data.status === 'approved' ? '✓ Approved' : '⚠ Flagged for Review';
    statusBadge.className = data.is_toxic ? 'status-badge toxic' : 'status-badge';

    // Update toxicity level
    toxicityBadge.textContent = data.toxicity_level.toUpperCase();
    toxicityBadge.className = 'level-badge';
    if (data.toxicity_level === 'moderate') toxicityBadge.className += ' moderate';
    if (data.toxicity_level === 'high') toxicityBadge.className += ' high';

    // Update confidence
    const confidence = Math.round(data.confidence * 100);
    confidenceText.textContent = confidence + '%';
    confidenceBar.style.width = confidence + '%';

    // Update message
    message.textContent = data.message;

    // Show result
    container.classList.remove('hidden');
}

// ===== Batch Filter Function =====
async function filterBatch() {
    const input = document.getElementById('batchInput').value.trim();
    
    if (!input) {
        alert('Please enter comments to analyze');
        return;
    }

    const comments = input.split('\n')
        .map(c => c.trim())
        .filter(c => c.length > 0);

    if (comments.length === 0) {
        alert('No valid comments found');
        return;
    }

    try {
        const response = await fetch(`${API_URL}/comments/batch-filter`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                comments: comments
            })
        });

        if (!response.ok) {
            const errorText = await response.text();
            console.error('Response status:', response.status, 'Body:', errorText);
            alert('Error: Server returned ' + response.status);
            return;
        }

        const data = await response.json();
        displayBatchResults(data);

    } catch (error) {
        console.error('Fetch error:', error);
        alert('Failed to filter batch: ' + error.message + '\nCheck browser console for details.');
    }
}

// ===== Display Batch Results =====
function displayBatchResults(data) {
    document.getElementById('statTotal').textContent = data.total;
    document.getElementById('statSafe').textContent = data.safe;
    document.getElementById('statToxic').textContent = data.toxic;

    const resultsList = document.getElementById('batchResultsList');
    resultsList.innerHTML = '';

    data.results.forEach((result, index) => {
        const item = document.createElement('div');
        item.className = 'result-item-batch ' + (result.is_toxic ? 'toxic' : 'safe');
        
        const confidence = Math.round(result.confidence * 100);
        
        item.innerHTML = `
            <div class="result-header">
                <strong>Comment ${index + 1}:</strong>
                <span class="level-badge ${result.toxicity_level === 'moderate' ? 'moderate' : result.toxicity_level === 'high' ? 'high' : ''}">
                    ${result.toxicity_level.toUpperCase()} (${confidence}%)
                </span>
            </div>
            <p style="margin-top: 8px; color: #666;">"${result.text}"</p>
        `;
        
        resultsList.appendChild(item);
    });

    document.getElementById('batchResultContainer').classList.remove('hidden');
}

// ===== Load Statistics =====
async function loadStats() {
    try {
        const response = await fetch(`${API_URL}/comments/stats`);
        const data = await response.json();

        document.getElementById('totalComments').textContent = data.total_comments;
        document.getElementById('toxicComments').textContent = data.toxic_count;
        document.getElementById('safeComments').textContent = data.safe_count;
        document.getElementById('toxicPercentage').textContent = Math.round(data.toxic_percentage) + '%';

    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// ===== Load on Page Load =====
document.addEventListener('DOMContentLoaded', function() {
    loadStats();
    
    // Refresh stats every 10 seconds
    setInterval(loadStats, 10000);
});

// ===== Keyboard Shortcuts =====
document.addEventListener('keydown', function(event) {
    // Ctrl+Enter to filter comment
    if (event.ctrlKey && event.key === 'Enter') {
        const input = document.getElementById('commentInput');
        if (input && document.activeElement === input) {
            filterComment();
        }
    }
});
