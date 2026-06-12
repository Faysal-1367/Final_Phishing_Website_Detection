document
.getElementById("checkBtn")
.addEventListener("click", async () => {

    let [tab] = await chrome.tabs.query({
        active: true,
        currentWindow: true
    });

    const currentUrl = tab.url;

    const response = await fetch(
        "http://127.0.0.1:5000/predict",
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                url: currentUrl
            })
        }
    );

    const data = await response.json();

    console.log("API Response:", data);

    const resultDiv =
        document.getElementById("result");

    if(data.prediction === "Legitimate")
{
    resultDiv.className = "safe";

    resultDiv.innerHTML = `
        <h3>SAFE WEBSITE</h3>
        <br>
        Confidence: ${data.confidence}%
     `;
}
    else
    {
        resultDiv.className = "phishing";

        resultDiv.innerHTML = `
            <h3>PHISHING WEBSITE</h3>
            <br>
            Confidence: ${data.confidence}%
         `;
    }

});