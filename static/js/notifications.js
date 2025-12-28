const socket = io();

// Listen for general notifications (Bootstrap alerts)
socket.on('notification', function (data) {
    showNotification(data.msg, data.type || 'info');
});

// Listen for specific complaint status updates
socket.on('status_update', function (data) {
    updateStatusInUI(data.complaint_id, data.status);
});

function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show shadow-sm`;
    alertDiv.style.position = 'fixed';
    alertDiv.style.top = '20px';
    alertDiv.style.right = '20px';
    alertDiv.style.zIndex = '9999';
    alertDiv.style.minWidth = '300px';

    alertDiv.innerHTML = `
        <div class="d-flex align-items-center">
            <div class="me-3">
                <i class="fas ${type === 'success' ? 'fa-check-circle' : 'fa-info-circle'}"></i>
            </div>
            <div>
                <strong>${type === 'success' ? 'Success!' : 'Update'}</strong><br>
                ${message}
            </div>
            <button type="button" class="btn-close ms-auto" data-bs-dismiss="alert"></button>
        </div>
    `;

    document.body.appendChild(alertDiv);

    // Auto-remove after 8 seconds
    setTimeout(() => {
        if (alertDiv) {
            const bsAlert = new bootstrap.Alert(alertDiv);
            bsAlert.close();
        }
    }, 8000);
}

function updateStatusInUI(complaintId, newStatus) {
    // Find status badge by data attribute or context
    const statusBadges = document.querySelectorAll(`[data-complaint-id="${complaintId}"] .status-badge, #status-${complaintId}`);

    statusBadges.forEach(badge => {
        // Update text
        badge.innerText = newStatus;

        // Update color class
        badge.className = badge.className.replace(/bg-\w+/, 'bg-' + getStatusColor(newStatus));

        // Add a subtle flash effect
        badge.parentElement.classList.add('animate-pulse');
        setTimeout(() => badge.parentElement.classList.remove('animate-pulse'), 2000);
    });
}

function getStatusColor(status) {
    const colors = {
        'Pending': 'warning',
        'In Progress': 'info',
        'Under Review': 'primary',
        'Resolved': 'success',
        'Rejected': 'danger',
        'Closed': 'secondary'
    };
    return colors[status] || 'secondary';
}