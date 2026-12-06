/* arrow function needed so consts aren't turned into globals. */
(() => {
    const songList = document.getElementById("song-list");
    if (!songList) return;

    const recordUrl = songList.dataset.recordUrl;
    const csrfToken = songList.dataset.csrfToken;

    songList.querySelectorAll("a.song-link").forEach((link) => {
        link.addEventListener("click", async (event) => {
            event.preventDefault();
            try {
                const response = await fetch(recordUrl, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                        "X-CSRFToken": csrfToken,
                    },
                    body: JSON.stringify({
                        title: link.dataset.title,
                        youtube_url: link.dataset.youtubeUrl,
                    }),
                });
                if (!response.ok) {
                    console.error("Recording failed:", response.status, await response.text());
                }
            } catch (err) {
                console.error("Recording failed:", err);
            }
            window.location.href = link.href;
        });
    });
})();
