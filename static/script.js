
const quoteText = document.getElementById("quote");
const newQuoteButton = document.getElementById("newQuote");
const pauseButton = document.getElementById("pauseQuotes");
const progressBar = document.getElementById("progressBar");
const refreshStatus = document.getElementById("refreshStatus");
const quoteCount = document.getElementById("quoteCount");

const REFRESH_INTERVAL = 3000;

let currentQuote = quoteText.textContent.trim();
let isPaused = false;
let isLoading = false;
let startTime = Date.now();


// FETCH NEW QUOTE FROM FLASK API

async function generateQuote() {

    if (isLoading) return;

    isLoading = true;

    try {

        const response = await fetch(
            `/api/quote?previous=${encodeURIComponent(currentQuote)}`,
            { cache: "no-store" }
        );

        if (!response.ok) {
            throw new Error("Failed to fetch quote");
        }

        const data = await response.json();

        // Fade out old quote

        quoteText.classList.add("fade-out");

        await new Promise(resolve => setTimeout(resolve, 300));

        // Display new quote

        currentQuote = data.quote;
        quoteText.textContent = currentQuote;

        quoteCount.textContent = data.total_quotes;

        // Fade in new quote

        quoteText.classList.remove("fade-out");

        if (!isPaused) {
            refreshStatus.textContent =
                "AUTO REFRESH · EVERY 3 SECONDS";
        }

    } catch (error) {

        console.error("Quote API error:", error);

        refreshStatus.textContent =
            "CONNECTION ERROR · TRYING AGAIN";

    } finally {

        startTime = Date.now();
        progressBar.style.width = "0%";

        isLoading = false;
    }
}


// AUTOMATIC QUOTE CHANGE

setInterval(() => {

    if (isPaused || isLoading) return;

    const elapsed = Date.now() - startTime;

    const progress = Math.min(
        (elapsed / REFRESH_INTERVAL) * 100,
        100
    );

    progressBar.style.width = `${progress}%`;

    if (elapsed >= REFRESH_INTERVAL) {
        generateQuote();
    }

}, 50);


// MANUAL NEW QUOTE BUTTON

newQuoteButton.addEventListener("click", () => {
    generateQuote();
});


// PAUSE AND RESUME

pauseButton.addEventListener("click", () => {

    isPaused = !isPaused;

    pauseButton.setAttribute("aria-pressed", isPaused);

    if (isPaused) {

        pauseButton.textContent = "Resume";

        refreshStatus.textContent =
            "AUTO REFRESH PAUSED";

    } else {

        pauseButton.textContent = "Pause";

        refreshStatus.textContent =
            "AUTO REFRESH · EVERY 3 SECONDS";

        startTime = Date.now();
        progressBar.style.width = "0%";

    }

});
