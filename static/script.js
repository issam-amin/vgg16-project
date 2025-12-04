document.getElementById('uploadForm').addEventListener('submit', function(event) {
    event.preventDefault();
    const formData = new FormData();
    const imageInput = document.getElementById('imageInput');
    formData.append('image', imageInput.files[0]);

    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        const resultsDiv = document.getElementById('results');
        resultsDiv.innerHTML = `<p>${data.message}</p>`;
        // You can also display the results of the search here
        // Example: resultsDiv.innerHTML += `<p>${data.results}</p>`;
    })
    .catch(error => {
        console.error('Error:', error);
    });
});
