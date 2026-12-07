/* arrow func is NEEDED here so that these consts don't become globals. */
(() => {
    const speakButton = document.getElementById("speak-button");
    const voiceStatus = document.getElementById("voice-status");
    const homeLink = document.getElementById("home-link");
    const queueLink = document.getElementById("queue-link");
    const recentlyPlayedLink = document.getElementById("recently-played-link");

    const queueCommands = [
        "queue",
        "q",
        "show queue",
        "show q",
        "up next",
        "what next",
        "what's next",
        "show que",
        "que",
    ];

    const homeCommands = [
        "home", 
        "go home", 
        "home page", 
        "homepage"
    ];

    const recentlyPlayedCommands = [
        "recently played", 
        "recent", 
        "recents", 
        "history"
    ];

    const clearRecentlyPlayedCommands = [
        "clear recently played", 
        "clear recent", 
        "clear recents", 
        "clear history",
        "delete recently played", 
        "delete recent", 
        "delete recents", 
        "delete history",
    ];

    const songCommands = {
        "sweet caroline": "sweet-caroline",
        "country roads": "country-roads",
        "a whole new world": "a-whole-new-world",
        "choosing texas": "choosin-texas",
        "pink pony club": "pink-pony-club",
        "living on a prayer": "livin-on-a-prayer",
    };

    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        speakButton.disabled = true;
        voiceStatus.style.cssText = "background-color: #ffffff;";
        voiceStatus.textContent = "Voice navigation isn’t available in this browser.";
        return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = "en-US";

    speakButton.addEventListener("click", () => {
        recognition.start();
        speakButton.disabled = true;
    });

    recognition.onstart = () => {
        voiceStatus.textContent = "Listening…";
    };

    recognition.onresult = (event) => {
        const spokenWords = event.results[0][0].transcript;
        const command = spokenWords.toLowerCase().trim().replace(/[.!?]+$/, "");
        const songPhrase = Object.keys(songCommands).find((phrase) => command.includes(phrase));

        if (recentlyPlayedCommands.includes(command)) {
            voiceStatus.textContent = "Opening Recently Played.";
            recentlyPlayedLink.click();
        } else if (homeCommands.includes(command)) {
            voiceStatus.textContent = "Going home.";
            homeLink.click();
        } else if (queueCommands.includes(command)) {
            voiceStatus.textContent = "Opening the queue.";
            queueLink.click();
        } else if (clearRecentlyPlayedCommands.includes(command)) {
            window.location.href = '/hello/?autoClick=true';
            voiceStatus.textContent = "Clearing Recently Played";
            const clearForm = document.getElementById("clear-recent");
            clearForm.submit();
        } else if (songPhrase) {
            voiceStatus.textContent = `Playing ${songPhrase}.`;
            const url = new URL(queueLink.href, window.location.origin);
            url.searchParams.set("song", songCommands[songPhrase]);
            window.location.href = url.toString();
        } else {
            voiceStatus.style.cssText = "background-color: #ffffff;";
            voiceStatus.textContent = `Heard “${spokenWords}”. Try saying “Home”, "What's Next", or “Recently Played”.`;
        }
    };

    recognition.onerror = (event) => {
        voiceStatus.style.cssText = "background-color: #ffffff;";
        voiceStatus.textContent = `Couldn't recognize speech (${event.error}).`;
    };

    recognition.onend = () => {
        speakButton.disabled = false;
    };
})();
