
document.addEventListener("DOMContentLoaded", () => {

    // Display current date
    const dateElement = document.getElementById("current-date");

    dateElement.textContent = new Date().toLocaleDateString(
        "en-IN",
        {
            weekday: "long",
            day: "numeric",
            month: "long",
            year: "numeric"
        }
    );

    // Check Flask backend connection
    async function checkBackend() {
        const statusElement =
            document.getElementById("backend-status");

        try {
            const response = await fetch("/api/health");

            if (!response.ok) {
                throw new Error("Backend connection failed");
            }

            const data = await response.json();

            statusElement.textContent =
                "● " + data.message + " Database: " + data.database;

            statusElement.style.color = "#159b68";

        } catch (error) {

            statusElement.textContent =
                "● Unable to connect to backend.";

            statusElement.style.color = "#e45c66";

            console.error(error);
        }
    }

    checkBackend();

});
