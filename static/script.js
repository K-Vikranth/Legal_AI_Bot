async function generateDraft() {
    const data = {
        party1_name: document.getElementById("party1_name").value,
        party1_address: document.getElementById("party1_address").value,
        party2_name: document.getElementById("party2_name").value,
        party2_address: document.getElementById("party2_address").value,
        dispute: document.getElementById("dispute").value
    };

    const response = await fetch("/generate-draft", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    const result = await response.json();
    document.getElementById("output").innerText = result.draft;
}

