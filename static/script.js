
async function predictRisk() {

    // Get values from HTML
    const tenure =
        document.getElementById("tenure").value;

    const monthly =
        document.getElementById("monthly").value;

    const total =
        document.getElementById("total").value;

    const contract =
        document.getElementById("contract").value;

    const internet =
        document.getElementById("internet").value;

    const payment =
        document.getElementById("payment").value;


    // Send data to Flask
    const response = await fetch("/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            tenure: tenure,
            monthly: monthly,
            total: total,
            contract: contract,
            internet: internet,
            payment: payment
        })
    });


    // Get response from Flask
    const data = await response.json();


    // Display result
    if (data.error) {

        document.getElementById("result").innerHTML =
            "Error: " + data.error;

    } else {

        document.getElementById("result").innerHTML =
            "Churn Risk: " + data.probability + "%<br>" +
            "Risk Level: " + data.risk + "<br>" +
            data.prediction;
    }
}

