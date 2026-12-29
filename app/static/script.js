async function apiRequest(url, options = {}) {
    const response = await fetch(url, options);
    const data = await response.json();

    if (!response.ok) {
        const message = typeof data.detail === "string"
            ? data.detail
            : JSON.stringify(data.detail);

        throw new Error(message);
    }

    return data;
}

function showResult(id, message, success) {
    const element = document.getElementById(id);

    element.textContent = message;
    element.className = success ? "success" : "error";
}

async function checkBalance() {
    const id = document.getElementById("accountId").value;

    try {
        const data = await apiRequest(`/accounts/${id}/balance`);

        showResult(
            "balanceResult",
            `Balance: ${data.balance} ${data.currency}`,
            true
        );
    } catch (error) {
        showResult("balanceResult", error.message, false);
    }
}

async function transferMoney() {

    const amountInput = document.getElementById("amount").value;

    if (
        amountInput.trim() === "" ||
        !Number.isFinite(Number(amountInput)) ||
        Number(amountInput) <= 0
    ) {
        showResult(
            "transferResult",
            "Please enter a valid transfer amount.",
            false
        );
        return;
    }

    const payload = {
        sender_id: Number(document.getElementById("senderId").value),
        receiver_id: Number(document.getElementById("receiverId").value),
        amount: Number(document.getElementById("amount").value)
    };

    try {
        const data = await apiRequest("/transfers", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        showResult(
            "transferResult",
            `Transfer completed. ID: ${data.transaction_id}`,
            true
        );
    } catch (error) {
        showResult("transferResult", error.message, false);
    }
}

async function loadTransactions() {
    try {
        const data = await apiRequest("/transactions");

        document.getElementById("history").textContent =
            JSON.stringify(data, null, 2);
    } catch (error) {
        document.getElementById("history").textContent =
            error.message;
    }
}