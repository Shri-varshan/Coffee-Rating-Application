const coffeeList = document.getElementById("coffeeList");
const statusMessage = document.getElementById("statusMessage");

async function loadCoffeeRatings() {
    statusMessage.textContent = "Loading coffee items...";
    try {
        const response = await fetch("/api/coffee");
        if (!response.ok) {
            throw new Error("Failed to load coffee items.");
        }

        const items = await response.json();
        renderCoffeeItems(items);
        statusMessage.textContent = "";
    } catch (error) {
        statusMessage.textContent = error.message;
    }
}

function renderCoffeeItems(items) {
    coffeeList.innerHTML = items
        .map((item) => `
            <article class="coffee-card">
                <div>
                    <h2>${escapeHtml(item.name)}</h2>
                    <p>${escapeHtml(item.votes.toString())} votes</p>
                </div>
                <button data-name="${escapeHtml(item.name)}">Vote</button>
            </article>
        `)
        .join("");

    document.querySelectorAll("button[data-name]").forEach((button) => {
        button.addEventListener("click", () => voteCoffee(button.dataset.name));
    });
}

function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

async function voteCoffee(name) {
    statusMessage.textContent = "Recording vote...";
    try {
        const response = await fetch("/api/coffee/vote", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({name}),
        });

        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.error || "Unable to register vote.");
        }

        statusMessage.textContent = `Voted for ${result.name}!`;
        await loadCoffeeRatings();
    } catch (error) {
        statusMessage.textContent = error.message;
    }
}

window.addEventListener("load", loadCoffeeRatings);
