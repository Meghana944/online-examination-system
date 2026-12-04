
const panels = document.querySelectorAll(".question-panel");
const numberButtons = document.querySelectorAll(".question-number");

const previousBtn = document.getElementById("previousBtn");
const nextBtn = document.getElementById("nextBtn");
const examForm = document.getElementById("examForm");
const timerDisplay = document.getElementById("timer");

let currentQuestion = 0;
let remainingSeconds = Math.max(
    0,
    Number(window.EXAM_REMAINING_SECONDS) || 0
);

let examSubmitted = false;


// Display a question
function showQuestion(index) {

    if (index < 0 || index >= panels.length) {
        return;
    }

    currentQuestion = index;

    panels.forEach((panel, i) => {
        panel.classList.toggle("active", i === index);
    });

    numberButtons.forEach((button, i) => {
        button.classList.toggle("active", i === index);
    });

    previousBtn.disabled = index === 0;
    nextBtn.disabled = index === panels.length - 1;

    previousBtn.style.opacity = previousBtn.disabled ? "0.5" : "1";
    nextBtn.style.opacity = nextBtn.disabled ? "0.5" : "1";
}


// Update answered question indicators
function updateAnsweredStatus() {

    panels.forEach((panel, index) => {

        const selected = panel.querySelector(
            'input[type="radio"]:checked'
        );

        numberButtons[index].classList.toggle(
            "answered",
            Boolean(selected)
        );
    });
}


// Previous question
previousBtn.addEventListener("click", () => {
    showQuestion(currentQuestion - 1);
});


// Next question
nextBtn.addEventListener("click", () => {
    showQuestion(currentQuestion + 1);
});


// Question number navigation
numberButtons.forEach((button, index) => {

    button.addEventListener("click", () => {
        showQuestion(index);
    });

});


// Listen for answer selection
examForm.addEventListener("change", updateAnsweredStatus);


// Countdown timer
function updateTimer() {

    const minutes = Math.floor(remainingSeconds / 60);
    const seconds = remainingSeconds % 60;

    timerDisplay.textContent =
        String(minutes).padStart(2, "0") + ":" +
        String(seconds).padStart(2, "0");

    if (remainingSeconds <= 0) {

        if (!examSubmitted) {
            examSubmitted = true;
            examForm.submit();
        }

        return;
    }

    remainingSeconds--;
}


// Submit confirmation
examForm.addEventListener("submit", function(event) {

    if (examSubmitted) {
        return;
    }

    const unanswered = Array.from(panels).filter(panel => {
        return !panel.querySelector('input[type="radio"]:checked');
    }).length;

    if (remainingSeconds > 0) {

        const message = unanswered > 0
            ? `You have ${unanswered} unanswered questions. Submit anyway?`
            : "Are you sure you want to submit your examination?";

        if (!confirm(message)) {
            event.preventDefault();
            return;
        }
    }

    examSubmitted = true;
});


// Start examination interface
showQuestion(0);
updateAnsweredStatus();
updateTimer();

const timerInterval = setInterval(() => {

    if (examSubmitted) {
        clearInterval(timerInterval);
        return;
    }

    updateTimer();

    if (remainingSeconds <= 0) {
        clearInterval(timerInterval);
    }

}, 1000);
