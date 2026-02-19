async function uploadResume() {

    const fileInput = document.getElementById("resumeFile");
    const resultText = document.getElementById("resultText");
    const loading = document.getElementById("loading");

    if (!fileInput.files.length) {
        alert("Please upload a resume first.");
        return;
    }

    const file = fileInput.files[0];
    const formData = new FormData();
    formData.append("file", file);

    loading.classList.remove("hidden");
    resultText.innerText = "";

    try {

        const response = await fetch("http://localhost:8000/roast", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        resultText.innerText = data.roast;

    } catch (error) {
        resultText.innerText = "Error connecting to backend.";
        console.error(error);
    }

    loading.classList.add("hidden");
}
