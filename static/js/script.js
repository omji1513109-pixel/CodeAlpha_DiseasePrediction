// ===============================
// HealthSense AI
// JavaScript
// ===============================

// ===============================
// BMI Auto Calculator
// ===============================

const heightInput = document.getElementById("height");
const weightInput = document.getElementById("weight");
const bmiInput = document.getElementById("bmi");

function calculateBMI() {

    if (!heightInput || !weightInput || !bmiInput) return;

    const height = parseFloat(heightInput.value);
    const weight = parseFloat(weightInput.value);

    if (height > 0 && weight > 0) {

        const bmi = weight / ((height / 100) * (height / 100));

        bmiInput.value = bmi.toFixed(1);

    } else {

        bmiInput.value = "";

    }

}

if (heightInput && weightInput) {

    heightInput.addEventListener("input", calculateBMI);
    weightInput.addEventListener("input", calculateBMI);

}

// ===============================
// Counter Animation
// ===============================

const counters = document.querySelectorAll(".counter");

if (counters.length > 0) {

    const animateCounter = (counter) => {

        const target = Number(counter.dataset.target);

        let current = 0;

        const increment = Math.max(1, Math.ceil(target / 120));

        const timer = setInterval(() => {

            current += increment;

            if (current >= target) {

                current = target;
                clearInterval(timer);

            }

            counter.textContent = current.toLocaleString();

        }, 20);

    };

    const observer = new IntersectionObserver((entries) => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                animateCounter(entry.target);

                observer.unobserve(entry.target);

            }

        });

    }, {

        threshold: 0.4

    });

    counters.forEach(counter => observer.observe(counter));

}

// ===============================
// Symptom Card Selection
// ===============================

const symptomCards = document.querySelectorAll(".symptom-card");

symptomCards.forEach(card => {

    const checkbox = card.querySelector("input[type='checkbox']");

    if (!checkbox) return;

    if (checkbox.checked) {
        card.classList.add("selected");
    }

    card.addEventListener("click", function () {

        checkbox.checked = !checkbox.checked;

        card.classList.toggle("selected", checkbox.checked);

    });

});

// ===============================
// Severity Slider
// ===============================

const severitySlider = document.getElementById("severity");
const severityValue = document.getElementById("severityValue");

if (severitySlider && severityValue) {

    severityValue.textContent = severitySlider.value;

    severitySlider.addEventListener("input", () => {

        severityValue.textContent = severitySlider.value;

    });

}

// ===============================
// Analyze Button + Loading Screen
// ===============================

const predictionForm = document.getElementById("predictionForm");
const analyzeBtn = document.getElementById("analyzeBtn");
const btnText = document.getElementById("btnText");
const btnSpinner = document.getElementById("btnSpinner");
const loadingScreen = document.getElementById("loadingScreen");

if (predictionForm) {

    predictionForm.addEventListener("submit", function () {

        if (analyzeBtn) {

            analyzeBtn.disabled = true;

        }

        if (btnText) {

            btnText.textContent = "Analyzing with AI...";

        }

        if (btnSpinner) {

            btnSpinner.classList.remove("d-none");

        }

        if (loadingScreen) {

            loadingScreen.style.display = "flex";

        }

    });

}

// ===============================
// Auto Scroll To Result
// ===============================

window.addEventListener("load", function () {

    const resultSection = document.getElementById("result");

    if (resultSection && resultSection.querySelector(".result-card")) {

        resultSection.scrollIntoView({

            behavior: "smooth",
            block: "start"

        });

    }

});
