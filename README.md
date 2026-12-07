# karao.ke

**A voice-controlled karaoke website for a TV and a phone.**

karao.ke is Group 7's project for **CSCI 4250**. The idea is to make karaoke something you can start from a browser rather than needing a dedicated karaoke machine. The TV or desktop displays the karaoke experience, while a phone is planned to handle voice commands and song selection.

> **Project status: Milestone 4 (December 2026).** The website now has a **Queue page** with six practice karaoke songs that play in an embedded YouTube player. Picking a song from the Queue adds it to **Recently Played**. The **Speak** button handles voice navigation (Home, Queue, Recently Played) and can **start a practice song by name**. Groundwork for separate phone and TV/desktop layouts is merged. The dedicated phone controller, player indicators, adding and removing queue songs by voice, and using the phone as a microphone are **not implemented yet**. The sections below separate what works in code from what is still planned or in progress.

## Contents

- [Milestone summary](#milestone-summary)
- [What's working now](#whats-working-now)
- [In progress on branches](#in-progress-on-branches)
- [Design and prototype](#design-and-prototype)
- [Usability testing](#usability-testing)
- [Tech stack](#tech-stack)
- [Local setup](#local-setup)
- [Running the website](#running-the-website)
- [Using voice commands](#using-voice-commands)
- [Running the voice-recognition test](#running-the-voice-recognition-test)
- [Project structure](#project-structure)
- [Contributing](#contributing)
- [Roadmap](#roadmap)
- [Project progress by milestone](#project-progress-by-milestone)
- [References](#references)

---

## Milestone summary

| Milestone | Approx. dates | Headline work |
| --- | --- | --- |
| **M1** | Oct 3 – Oct 18, 2026 | Django project and repo set up; standalone speech-recognition proof of concept; first styling; first paper prototype |
| **M2** | Oct 19 – Nov 9, 2026 | UI overhaul; homepage at `/`; session-based Recently Played backend; interactive PowerPoint prototype and demo video |
| **M3** | Nov 9 – Nov 18, 2026 | Speak button with in-browser voice navigation; Y/N confirmation in the voice test; usability test plan; groundwork for phone vs. desktop layouts |
| **M4** | Nov 19 – Dec 7, 2026 | Queue page with embedded YouTube playback; playing songs by voice; Recently Played filled automatically; JavaScript moved into static files; mobile-routing helper merged; footer and style fixes |

Full details are in [Project progress by milestone](#project-progress-by-milestone).

---

## What's working now

### Django website

- A homepage at **`/`** (also at **`/hello/`**) with a link to the Queue and the **Recently Played** list.
- A **Queue page** at **`/queue/`** that lists six practice karaoke songs:
  - *Sweet Caroline* by Neil Diamond
  - *Take Me Home, Country Roads* by John Denver
  - *A Whole New World (Duet)* (Disney)
  - *Choosin' Texas* by Ella Langley
  - *Pink Pony Club* by Chappell Roan
  - *Livin' on a Prayer* by Bon Jovi
- **Embedded YouTube playback:** choosing a song (`/queue/?song=<key>`) loads its karaoke video in an autoplaying player, with a link to open it on YouTube.
- **Recently Played fills automatically:** clicking a song on the Queue page records it in Recently Played before the video loads.
- Session-based song history: up to **8 recently played songs per browser session**, newest first. Playing the same video again moves it to the top instead of adding a duplicate.
- A **Clear history** button when there are songs in the list.
- A shared purple-and-white layout with a header (Home, Queue and Recently Played links, plus the Speak button) and a footer.
- Responsive styling for smaller screens.
- Django's built-in admin page at **`/admin/`**.

### Voice commands (Speak button)

The **Speak** button in the header listens for one spoken command using the browser's built-in Web Speech API:

| Say | Result |
| --- | --- |
| "home" | Goes to the homepage |
| "recently played" | Jumps to the Recently Played section |
| "queue", "show queue", "up next", "what's next" (and similar) | Opens the Queue page |
| A practice song name, e.g. "sweet caroline", "country roads", "a whole new world", "choosing texas", "pink pony club", "living on a prayer" | Opens the Queue page and plays that song |
| anything else | Shows what was heard and suggests a command to try |

The status text next to the button shows "Listening…", the action taken, or an error. If the browser doesn't support speech recognition, the button is disabled and a message explains why.

**Known gap:** a song started **by voice** plays, but it is **not** added to Recently Played. Only songs clicked on the Queue page are recorded. (`queue.js` posts to the record endpoint on click; the voice path in `base.js` goes straight to the Queue URL.)

### Mobile vs. desktop groundwork

`proj/karao/ke/bl/HelperBL.py` is a business-logic helper class. It has:

- a flag for detecting mobile users (currently set with `?mobile=1` for testing) and a `getUserLayout()` method that returns `"mobile"` or `"desktop"`;
- the shared `get_youtube_video_id()` function, which pulls the video ID out of standard, short (`youtu.be`), embed and Shorts YouTube links.

Separate phone and TV templates are **not built yet**. Every device currently sees the same pages.

### Speech-recognition proof of concept

`Testing/songSelectionTest.py` is a separate command-line program. It uses a microphone and Google's speech-recognition service to recognize two sample song requests:

- *Pump Up the Jam*
- *Doctor Worm*

After it hears a request, it asks **"Is that right? (Y/N)"** and lets you retry if it misheard. It calibrates for background noise and handles timeouts, unclear speech, microphone problems and connection errors. The team tested it successfully with TV audio playing in the background. It prints the result in the terminal; it does **not** communicate with the Django website.

---

## In progress on branches

This work is in the repository but has **not been merged into `main`**, so it is not part of the running site:

| Branch | What it adds |
| --- | --- |
| `mason-home-page-and-voice-commands` | A dedicated welcome home page (`templates/home/home.html`) at `/`, and more phrasings for voice commands ("go home", "homepage", "recent", "history", "que") |
| `audra00-patch-3` to `audra00-patch-6` | Small `style.css` and `queue.html` styling tweaks |

Many other branches in the repo have already been merged through pull requests. Update this table as branches are merged or deleted.

---

## Design and prototype

For Milestone 2, the team created an interactive PowerPoint prototype and a demonstration video showing how the finished experience is expected to work. **These screens describe the design, not features that are all running in Django today.** The prototype and video were submitted with the team's milestone materials; they are not part of this repository.

| Prototype feature | Intended behavior | Current state (M4) |
| --- | --- | --- |
| Home screen | Show the karaoke interface, player indicators and a short Recently Played list | Homepage and Recently Played exist; player indicators are not implemented |
| Player indicators | Show up to 5 players; empty slots are white and occupied slots are green | Prototype only |
| Navigation | Move between Home, the Queue and Recently Played | Implemented with links and voice commands; Recently Played is still a section of the homepage, not its own page |
| Phone interface | Give phone users a mobile layout with access to the same main areas | Responsive layout and mobile-detection groundwork exist; dedicated phone-controller flow is not implemented |
| Speak button | Let a user start listening and move through options with voice commands | Implemented in the browser for navigation and starting practice songs; not yet a phone-only control |
| Now Playing/loading | Show a transition while the chosen YouTube video loads | Not implemented; the video loads directly on the Queue page |
| YouTube playback | Embed the selected video and return home when it ends or is stopped | Embedded playback works on the Queue page; automatic return home is not implemented |

### Changes since the first paper prototype

- Added a Recently Played area to the planned home screen.
- Expanded the planned navigation/menu behavior for phone and TV/desktop layouts.
- Worked out a clearer flow from requesting a song, to selecting it, to loading and playback, and then returning home.
- Replaced the open-ended add-player idea with a **maximum of 5 players** in the design.

---

## Usability testing

The team wrote a usability test plan for the application in Milestone 3.

**Tasks participants will attempt:**

1. Connect their phones to the TV.
2. Use voice recognition to add multiple songs to the queue.
3. Delete songs from the queue.
4. Start a song and use their phone as a microphone.
5. View the recently played songs.

**Setup:** Sessions run over a Discord call with a webcam. Participants are recruited from a group of testers Audra has arranged.

| Role | Team member |
| --- | --- |
| Facilitator | Mason |
| Observer | Christopher |
| Computer | Dominic |

Tasks 1–4 depend partly on features that are not fully built (phone connection, adding and removing queue songs by voice, phone microphone). Those parts are run against the prototype or simulated by the "Computer" role. Task 5 and playing a song can now be done on the real site.

---

## Tech stack

| Area | Technology |
| --- | --- |
| Language | Python 3.14 (the version used in the existing setup instructions) |
| Web framework | Django 6.1.2 |
| Database and sessions | SQLite and Django sessions in local development |
| Frontend | Django templates, HTML, CSS and JavaScript (`static/js/base.js`, `static/js/queue.js`) |
| Voice commands in the site | Browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`) |
| Speech-recognition test | [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) using Google Web Speech API |
| Microphone access (test) | PyAudio |
| Playback | Embedded YouTube videos |

There is currently **no `requirements.txt`** in the repository. Install the dependencies manually as shown below.

---

## Local setup

### Requirements

- Python 3.14
- Git
- A browser with speech recognition support (for example, Chrome) to use the Speak button
- A microphone and internet access for voice commands and the separate voice test

### 1. Clone the repository

```bash
git clone https://github.com/brewInstallMetroid/karao.ke.git
cd karao.ke
```

### 2. Create a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install "django==6.1.2" SpeechRecognition pyaudio
```

Only Django is needed to run the website. `SpeechRecognition` and `pyaudio` are only for the separate voice test.

If PyAudio fails to install, it may need PortAudio development libraries on your system:

- macOS (Homebrew): `brew install portaudio`
- Debian/Ubuntu: `sudo apt install portaudio19-dev python3-dev`
- Windows: first try `python -m pip install pyaudio`; available wheels depend on the Python version and platform.

The `.venv/` directory is ignored by Git and should not be committed.

---

## Running the website

Start from the repository root, then move into the **`proj/`** directory. The template configuration uses relative paths, so running Django from this folder matters.

```bash
cd proj
python manage.py migrate
python manage.py runserver
```

Open one of these addresses:

| URL | Purpose |
| --- | --- |
| `http://127.0.0.1:8000/` | Homepage and Recently Played section |
| `http://127.0.0.1:8000/hello/` | Alternate route to the same homepage |
| `http://127.0.0.1:8000/queue/` | Queue page with the practice songs |
| `http://127.0.0.1:8000/queue/?song=sweet-caroline` | Queue page playing a specific song |
| `http://127.0.0.1:8000/admin/` | Django admin |

Song keys for `?song=`: `sweet-caroline`, `country-roads`, `a-whole-new-world`, `choosin-texas`, `pink-pony-club`, `livin-on-a-prayer`.

You can create a local admin account with:

```bash
python manage.py createsuperuser
```

**What to expect:** At first, Recently Played says no songs have been played. Open the Queue, click a song, and it will play and appear in Recently Played when you return to the homepage.

---

## Using voice commands

1. Run the website as above and open `http://127.0.0.1:8000/` in a supported browser. Microphone access works on `localhost`/`127.0.0.1`; on other addresses the browser will usually require HTTPS.
2. Click **Speak** and allow microphone access if prompted.
3. When the status says "Listening…", say a command from the [voice commands table](#voice-commands-speak-button), for example **"what's next"** or **"pink pony club"**.
4. The page navigates or starts the song, and the status text confirms what happened. The button is disabled while listening and re-enables when recognition ends.

> **Privacy:** In Chrome, the Web Speech API sends audio to Google's servers for recognition. It is not offline.

---

## Running the voice-recognition test

Open another terminal at the **repository root** (not inside `proj/`) with your virtual environment active:

```bash
python Testing/songSelectionTest.py
```

1. Allow the program to calibrate the microphone for about a second.
2. Press **Enter** when prompted, then say *Pump Up the Jam* or *Doctor Worm*.
3. It listens for up to 5 seconds for speech, with a phrase limit of 8 seconds.
4. Confirm the recognized song with **Y**, or answer **N** to try again. Press **Q** and Enter to quit.

If nothing is heard, the words cannot be understood, or the speech service is unavailable, the program prints an error message and allows another attempt.

> **Privacy:** The test uses Google's online recognition service, so microphone audio is sent to that service for transcription. It is not an offline recognition tool.

---

## Project structure

```text
karao.ke/
├── README.md
├── .gitignore
├── Testing/
│   └── songSelectionTest.py       # Standalone voice-recognition demo
└── proj/                          # Run manage.py from here
    ├── manage.py
    └── karao/
        └── ke/
            ├── settings.py        # Django configuration
            ├── urls.py            # Home, queue, admin, record/clear routes
            ├── views.py           # Home, Queue and Recently Played logic
            ├── asgi.py
            ├── wsgi.py
            ├── bl/
            │   ├── HelperBL.py    # Business-logic helper (mobile flag, YouTube IDs)
            │   └── README.md
            ├── templates/
            │   ├── base.html      # Shared layout, nav and Speak button
            │   ├── queue.html     # Queue page and embedded player
            │   └── hello/
            │       └── hello.html # Homepage and Recently Played
            └── static/
                ├── css/style.css
                ├── js/
                │   ├── base.js    # Voice commands (Speak button)
                │   └── queue.js   # Records clicked songs in Recently Played
                └── images/        # Static image assets
```

This is a guide to the main source files, not a listing of every generated Python or Django file.

---

## Contributing

1. Create a branch from `main` using a descriptive name (for example, `isaac-readme-update`).
2. Use the team's commit-message prefixes: `IMPL:`, `BUGF:`, `DEVOPS:`, `DOCS:` and `TEST:`.
3. Open a pull request into `main`, include a short description, and explain how the changes were checked. Follow whichever review/merge process the team is currently using.
4. Keep business logic in `proj/karao/ke/bl/` where possible, and put page scripts in `static/js/` rather than inline in templates.
5. Avoid committing local databases, virtual environments, Python caches, IDE configuration and secrets. See `.gitignore`.
6. Keep this README updated when a prototype feature becomes an implemented website feature.

**Before deployment:** `settings.py` currently contains a development `SECRET_KEY`, has `DEBUG = True`, and does not have production hosts configured. These settings are for local development and need to be secured before publishing the app.

---

## Roadmap

- [x] Create the Django project and initial site layout *(M1)*
- [x] Build a standalone voice-recognition proof of concept *(M1)*
- [x] Add a homepage at `/` *(M2)*
- [x] Add a session-based Recently Played backend and homepage display *(M2)*
- [x] Create and demonstrate the Milestone 2 interactive paper prototype *(M2)*
- [x] Add Y/N confirmation and improved prompts to the voice-recognition test *(M3)*
- [x] Add a Speak button with voice navigation between Home and Recently Played *(M3)*
- [x] Write the usability test plan *(M3)*
- [x] Add a Queue page and voice navigation to it *(M4)*
- [x] Add embedded YouTube playback for practice songs *(M4)*
- [x] Start a practice song by voice *(M4)*
- [x] Fill Recently Played automatically when a song is played from the Queue *(M4)*
- [x] Merge the mobile-detection helper groundwork *(M4)*
- [ ] Record songs started by voice in Recently Played
- [ ] Merge the dedicated welcome home page and expanded voice phrasings
- [ ] Show separate phone and TV/desktop templates
- [ ] Add songs to and remove songs from the queue by voice
- [ ] Use the phone as the microphone and voice controller
- [ ] Build the player indicators (up to 5 players)
- [ ] Add the Now Playing/loading view and return home when a song ends
- [ ] Create the full Recently Played view
- [ ] Run usability tests and act on the findings
- [ ] Add a `requirements.txt` and application-level automated tests
- [ ] Prepare production configuration and deployment setup

Completed prototype tasks are design milestones; they do not mean the corresponding feature is already functional in the Django site.

---

## Project progress by milestone

### Milestone 4 (current, Nov 19 – Dec 7, 2026)

**Implementation (merged into `main`):**

- **Queue page and voice navigation to it** (PR #13, Tyrone): added `/queue/`, a Queue link in the header, and voice commands such as "show queue" and "what's next."
- **Demo karaoke videos on the Queue** (PR #17, Tyrone): six practice songs, each playable in an embedded, autoplaying YouTube player.
- **Play a song with the Speak button** (PR #20, Mason): saying a practice song's name opens the Queue and plays it.
- **Recently Played logic** (PR #19, Christopher): clicking a song on the Queue now records it in Recently Played; the YouTube-link parser moved into `HelperBL`; inline JavaScript moved out of `base.html` into `static/js/base.js` and `static/js/queue.js`; `.gitignore` updated.
- **Mobile vs. desktop groundwork** (PR #10, Christopher): merged the `HelperBL` helper class and the `bl/` business-logic folder, with layout styling updates.
- **Footer fix** (PR #18, Christopher): fixed the footer's layout.
- **UI and styling** (PRs #14, #15, #16, Audra): header (`base.html`) and `style.css` updates.

### Milestone 3 (Nov 9 – Nov 18, 2026)

- **Implementation:** Added a Speak button with in-browser voice navigation between Home and Recently Played (PR #12, Tyrone). Added Y/N confirmation, clearer prompts and better retry handling to the voice test, which was tested successfully with TV audio in the background (PR #9, Tyrone). Started the business-logic helper class for mobile vs. desktop template routing and worked on the footer (Christopher, on a branch at the time). Started the Queue page (Tyrone, on a branch at the time).
- **Usability:** Wrote a usability test plan covering connecting phones, queuing and deleting songs by voice, singing with the phone as a microphone, and viewing recently played songs.
- **Video:** Recorded an implementation progress demo showing the homepage and voice navigation.
- **Documentation:** Documented the runnable prototype's features and the differences between the original paper prototype and the newer design, and updated the README for Milestone 3 (PR #8, Isaac).

### Milestone 2 (Oct 19 – Nov 9, 2026)

- **Prototype:** Created an interactive PowerPoint paper prototype covering phone and TV/desktop navigation and the song-request-to-playback flow, plus a demonstration video.
- **Design:** Refined the design with Recently Played, a five-player limit and clearer navigation.
- **Implementation:** Fixed static files not loading and finished a major UI overhaul with Audra's designs (Christopher). Added a working homepage route at `/` and server-side Recently Played storage, including recording and clearing entries (Isaac's changes, reviewed and merged by Christopher). Added basic smaller-screen support.
- **Documentation:** Wrote a full project README with overview and setup instructions (PR #6, Isaac).
- **Team tooling:** Connected Discord to GitHub for commit and pull request updates.

### Milestone 1 (Oct 3 – Oct 18, 2026)

- **Setup:** Created the Git repository, the Django project, a base template and an initial "hello" page at `/hello/` (Christopher). Added `.gitignore` rules and removed binaries and caches from the repo.
- **Voice proof of concept:** Built and tested standalone microphone-based song recognition (`Testing/songSelectionTest.py`), based on a YouTube tutorial (Mason). Extended it with a request loop, spoken feedback, and handling for unknown songs and errors (Tyrone).
- **Styling:** Added the first `style.css` and `base.html` layout (Audra).
- **Documentation:** Added the tutorial links to the README (PR #3, Mason).
- **Submission:** Submitted the first paper prototype, tutorial code and a demonstration.

---

## References

- [Project repository](https://github.com/brewInstallMetroid/karao.ke)
- [Voice-recognition tutorial](https://www.youtube.com/watch?v=MRugVs73cVA)
- [SpeechRecognition documentation](https://pypi.org/project/SpeechRecognition/)
- [Web Speech API (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)
- [Django documentation](https://docs.djangoproject.com/en/6.1/)
