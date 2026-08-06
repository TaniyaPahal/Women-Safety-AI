// Dashboard JavaScript
document.addEventListener('DOMContentLoaded', function () {
    console.log("Dashboard JS Loaded Successfully.");

    // SOS Alert Button functionality (if present)
    const sosButton = document.getElementById('sosBtn');
    if (sosButton) {
        sosButton.addEventListener('click', function () {
            if (confirm("⚠️ Are you sure you want to trigger an Emergency SOS alert?")) {
                alert("🚨 Emergency SOS triggered! Alerting registered contacts and authorities...");
                // You can add an AJAX / Fetch call here to notify backend /send-sos route
            }
        });
    }
});