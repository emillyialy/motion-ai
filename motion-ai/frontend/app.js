async function send() {
    const formData = new FormData()

    formData.append(
        "image",
        document.getElementById("image").files[0]
    )

    formData.append(
        "video",
        document.getElementById("video").files[0]
    )

    const response = await fetch(
        "http://localhost:8000/generate",
        {
            method: "POST",
            body: formData
        }
    )

    const data = await response.json()

    console.log(data)
}