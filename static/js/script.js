// Global Script JS
document.addEventListener('DOMContentLoaded', function () {
    console.log("Global Women Safety AI Script Loaded.");

    // Auto-dismiss alerts after 4 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            let bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 4000);
    });
});