// Predict Page JavaScript
document.addEventListener('DOMContentLoaded', function () {
    console.log("Predict JS Loaded Successfully.");

    const predictForm = document.querySelector('form');
    if (predictForm) {
        predictForm.addEventListener('submit', function (e) {
            const location = document.getElementById('location').value.trim();
            const time = document.getElementById('time').value;
            const situation = document.getElementById('situation').value.trim();

            if (!location || !time || !situation) {
                e.preventDefault();
                alert("Please fill in all fields before analyzing risk.");
            }
        });
    }
});