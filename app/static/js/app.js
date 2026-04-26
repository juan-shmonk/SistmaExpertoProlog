const menuToggle = document.querySelector(".menu-toggle");
const sidebar = document.querySelector(".sidebar");

if (menuToggle && sidebar) {
    menuToggle.addEventListener("click", () => {
        const isOpen = sidebar.classList.toggle("open");
        menuToggle.setAttribute("aria-expanded", String(isOpen));
    });
}

const questions = Array.from(document.querySelectorAll("[data-question]"));
const progressBar = document.querySelector("#progressBar");
const progressText = document.querySelector("#progressText");

function updateProgress() {
    if (!questions.length || !progressBar || !progressText) {
        return;
    }

    const answered = questions.filter((question) => {
        const checked = question.querySelector("input[type='radio']:checked");
        return checked && checked.value !== "unknown";
    }).length;
    const percent = Math.round((answered / questions.length) * 100);
    progressBar.style.width = `${percent}%`;
    progressText.textContent = `${percent}% completo`;
}

questions.forEach((question) => {
    question.addEventListener("change", updateProgress);
});

updateProgress();
