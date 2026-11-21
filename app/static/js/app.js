/* ── Sidebar toggle (doctor layout) ── */
const menuToggle = document.querySelector(".menu-toggle");
const sidebar = document.querySelector(".sidebar");

if (menuToggle && sidebar) {
    menuToggle.addEventListener("click", () => {
        const isOpen = sidebar.classList.toggle("open");
        menuToggle.setAttribute("aria-expanded", String(isOpen));
    });
}

/* ── Progress bar (evaluation forms) ── */
const questions = Array.from(document.querySelectorAll("[data-question]"));
const progressBar = document.querySelector("#progressBar");
const progressText = document.querySelector("#progressText");
const form = document.querySelector("form");
const countMode = form?.dataset.progressMode === "count";

function updateProgress() {
    if (!questions.length || !progressBar || !progressText) return;

    const answered = questions.filter((q) => {
        const checked = q.querySelector("input[type='radio']:checked");
        return checked && checked.value !== "unknown";
    }).length;

    const percent = Math.round((answered / questions.length) * 100);

    // Animate fill
    progressBar.style.width = `${percent}%`;
    progressBar.setAttribute("aria-valuenow", percent);

    // Label format
    if (countMode) {
        progressText.textContent = `${answered} de ${questions.length} respondidas`;
    } else {
        progressText.textContent = `${percent}% completo`;
    }

    // Color feedback
    if (percent === 100) {
        progressBar.style.background = "#16a34a";
    } else if (percent >= 50) {
        progressBar.style.background = "#0f766e";
    } else {
        progressBar.style.background = "#0f766e";
    }
}

questions.forEach((q) => q.addEventListener("change", updateProgress));
updateProgress();
