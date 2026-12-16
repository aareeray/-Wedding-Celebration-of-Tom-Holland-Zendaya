# The Wedding Celebration of Tom Holland & Zendaya

An interactive vintage-editorial wedding invitation web experience featuring a **Royal Mail wax-seal opening cover**, **VIP Guest Entry Pass** with QR code (`TZ-2026-2477`), **Analog Turntable Player** (Side A & B), **Kinetic 3D Story**, live countdown timer, event rundown, RSVP form, guestbook, and wedding gift registry (BCA, Mandiri, QRIS).

---

## Screenshots

### Vintage Wax-Seal Invitation Cover
![Wax Seal Cover](screenshots/wax-seal-cover.png)

### Main Hero & VIP Guest Entry Pass (`TZ-2026-2477`)
![VIP Pass and Hero](screenshots/vip-pass-and-hero.png)

### Analog Turntable Player & Kinetic 3D Story
![Turntable and Story](screenshots/turntable-and-story.png)

---

## Key Features

- **Wax-Seal Envelope Opening:** Interactive vintage wax-seal cover that unlocks the full wedding celebration.
- **VIP Guest Entry Pass:** Personalized pass (`TZ-2026-2477`) with dynamic QR code.
- **Analog Turntable Player:** Interactive Side A & B vinyl turntable with generative analog synthesizer playback.
- **Kinetic 3D Story & Profiles:** Three story chapters paired with Bride & Groom profiles, countdown timer, and event rundown.
- **RSVP, Guestbook & Registry:** Interactive RSVP form, guestbook wishes, and wedding gift details (BCA, Mandiri, QRIS).

---

## Project Structure

```text
wed-invt-v2/
├── index.html          # Main invitation entry
├── assets/             # Compiled JS/CSS bundles
├── images/             # Couple & story photography
├── audio/              # Audio assets
├── server.py           # Python local HTTP server with range & SPA support
├── start.bat           # Windows quick launcher
└── screenshots/        # Desktop (1440x900) screenshots
```

---

## Run Locally

### Prerequisites
- **Python 3.8+**

### Start the Server
```bash
python server.py 3290 --no-open
```
*(Or omit the port argument to default to `http://localhost:3000`.)*

Then open **[http://localhost:3290](http://localhost:3290)** in your browser.
