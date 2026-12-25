# Kaskadix-Player for Enigma2

![Kaskadix-Player](images/kaskadix-player-logo-text.png)

*Formerly called **Stream-Player** – same plugin, it updates by itself; settings, lists and links stay the same.*

**Live TV, movies, series and media libraries from your own sources – in one plugin for Linux receivers with a Python 3 image (openATV, OpenPLi, OpenBH …).**

*Deutsch: siehe [unten](#deutsch).*

Kaskadix-Player ships **no channels, films or playlists**. You add your own legal sources – free M3U lists, your own Xtream account, your Plex/Jellyfin/Emby server – and use the built-in public media libraries (e.g. ARD, ZDF, arte, SRF, MediathekViewWeb).

> **Status:** public beta. Tested on openATV 7.6 and 8.0, OpenPLi and OpenBH (VU+ Duo 4K Lite, VU+ Ultimo 4K). Not tested yet, but should work: OpenViX, Egami, Pure2, Open Vision. **Not** for VTi or other Python 2 images. Feedback is welcome.
>
> **Dreambox:** works on Dreamboxes running an OE-Alliance/OpenPLi image (e.g. openATV or OpenPLi on a DM900/DM920). **Not** available for DreamOS, Dreambox's own system (e.g. Dreambox One/Two) – it uses a different package format (.deb) and software base. A DreamOS version may come later if volunteers with such a box help testing.

## Highlights

- **Live TV:** many lists merged into one channel list, identical channels combined, automatic switch to a backup stream when one fails, expired links reloaded by themselves, smart groups (topics, countries), favorites, search, quick channel find by typing.
- **Programme guide (EPG)** from your lists and free sources, assigned automatically – also by hand.
- **Movies & series** from Plex, Jellyfin, Emby and Xtream, with posters, «continue watching» and film details (TMDB).
- **Media libraries:** ARD, ZDF, arte, SRF/RTS/RSI/RTR, MediathekViewWeb, free films, live streams of public broadcasters.
- **Recordings and downloads** to hard disk, USB or NAS – also series recordings, replay (pause/rewind live TV), subtitles (OpenSubtitles).
- **VPN tunnel (WireGuard)** per channel, list or library – only Kaskadix-Player's streams use it.
- **Parental control** with PIN and a separate 18+ area.
- **Settings page in the browser** (home network only), home-network M3U export for other players, diagnosis report.
- **8 languages:** English, German, Italian, French, Spanish, Dutch, Polish, Turkish (manual in English and German). Film information and streaming services follow your language and country.
- Fast and light: designed for the box's small CPU and memory; picture usually within 1–2 seconds.

## Installation

**Easiest** – on the box via Telnet/SSH (always fetches the newest version, checks the file, installs it):
```
wget -qO- https://raw.githubusercontent.com/kaskadix/stream-player-releases/main/install.sh | sh
```
Then restart the user interface (e.g. `init 4 && sleep 3 && init 3`) and open Kaskadix-Player. The **box check** shows whether your image is missing anything and installs it on request.

**Or by hand:** download the newest package (fixed link, always the current version):
[`stream-player_latest_all.ipk`](https://raw.githubusercontent.com/kaskadix/stream-player-releases/main/packages/stream-player_latest_all.ipk) – copy it to `/tmp` on the box (e.g. via FTP) and install it via the menu (install local extensions) or:
```
opkg install /tmp/stream-player_latest_all.ipk
```

After that, Kaskadix-Player finds new versions by itself (menu **Update**) and installs them at the push of a button.

**Manual:** built into the plugin at `http://<box address>:8098/manual` (German: `/anleitung`), with pictures – also reachable via a QR code in the help on the box.

## Test versions (beta)
Every box gets only versions we have tested ourselves. **Test versions are open to everyone who wants to help** – they only need a short approval, so that nobody gets an untested version by accident: on the box open MENU › Update and press MENU. It shows the tester ID of your box (it tells nothing about you). Post it in the forum thread of Kaskadix-Player; once it is approved you can switch to Beta there.

## Requirements

| What | For | Needed? |
| --- | --- | --- |
| Image whose user interface (Enigma2) uses Python 3 – **not** VTi | Kaskadix-Player itself | yes |
| GStreamer | playback | included in every image |
| ServiceApp with exteplayer3 | more stable playback | recommended (box check installs it) |
| WireGuard: kernel module + `wireguard-tools` | VPN tunnel | only for VPN |
| ffmpeg | recordings, picture/sound details | recommended |

**Space:** about 7 MB in the box's internal memory. Logos, posters, recordings and downloads go to hard disk, USB or NAS (never filling the internal memory).

## Support

Problems? Please open the **diagnosis report** (`http://<box address>:8098/diagnose`, also from the phone) and post it in the plugin's forum thread. The report contains **no** credentials and nothing about **what** you watch.

## Support the project

Kaskadix-Player is free and stays free – no paid extras, no advertising. If you would like to support further development, you can buy me a coffee at **[ko-fi.com/kaskadix](https://ko-fi.com/kaskadix)** (on the box: MENU › Support Kaskadix-Player, with a QR code). Entirely voluntary – thank you!

## Sources and thanks

- Thank you to the [MediathekViewWeb](https://mediathekviewweb.de) team for permission to use their search (Kaskadix-Player queries it sparingly and page by page).
- Subtitles provided by [OpenSubtitles.com](https://www.opensubtitles.com).
- Film and series information: [TMDB](https://www.themoviedb.org). This product uses the TMDB API but is not endorsed or certified by TMDB.
- Streaming service information: [JustWatch](https://www.justwatch.com) (via TMDB).
- Free programme guides: the [iptv-org](https://github.com/iptv-org/epg) project.

## Legal notice

Kaskadix-Player is a media player. It contains and distributes no channels, films, series or playlists and is not affiliated with any provider; it only ships references to publicly and freely available services (e.g. public broadcasters' media libraries). You are responsible for the sources you add: use only sources you are entitled to use, and respect the laws of your country and the providers' terms – including for recordings, downloads and VPN. Recordings and downloads are for private use only. Kaskadix-Player is provided free of charge and without any warranty; use it at your own risk, liability is excluded to the extent permitted by law. Kaskadix-Player sends no usage data to the developer. Trademarks belong to their owners; Kaskadix-Player is not endorsed or certified by them. Parental controls are an aid, not a substitute for adult supervision.

## Licence

Kaskadix-Player is **freeware** – Copyright (c) 2026 Kaskadix, all rights reserved. Free for private, non-commercial use; may only be passed on unmodified and free of charge. Modifying, selling, bundling with paid offers, inclusion in images, package feeds or plugin collections and reuse of code only with written permission from Kaskadix. Full text: `LICENSE.txt` inside the plugin (`/usr/lib/enigma2/python/Plugins/Extensions/StreamPlayer/LICENSE.txt`).

## This repository

| File | Purpose |
| --- | --- |
| `install.sh` | Installation command (newest version, checksum, Python 3 check) |
| `packages/stream-player_latest_all.ipk` | Always the newest version |
| `packages/` | All published packages |
| `latest.json`, `versions.json` | Version information read by the plugin |
| `RELEASES.md` | What is new in each stable version (summary) |
| `CHANGELOG.md` | Every single step, including betas (German, with short English notes) |

---

## Deutsch

*Früher **Stream-Player** – dasselbe Plugin, es aktualisiert sich selbst; Einstellungen, Listen und Links bleiben gleich.*

**Live-TV, Filme, Serien und Mediatheken aus eigenen Quellen – in einem Plugin für Linux-Boxen mit Python-3-Image (openATV, OpenPLi, OpenBH …).**

Kaskadix-Player bringt **keine Sender, Filme oder Listen** mit. Du trägst deine eigenen, legalen Quellen ein – freie M3U-Listen, dein Xtream-Zugang, dein Plex-/Jellyfin-/Emby-Server – und nutzt die eingebauten öffentlichen Mediatheken (z.B. ARD, ZDF, arte, SRF, MediathekViewWeb).

> **Stand:** öffentliche Beta. Geprüft auf openATV 7.6 und 8.0, OpenPLi und OpenBH. Noch nicht geprüft, sollte aber laufen: OpenViX, Egami, Pure2, Open Vision. **Nicht** für VTi und andere Python-2-Images. Rückmeldungen sind willkommen.
>
> **Dreambox:** läuft auf Dreamboxen mit einem OE-Alliance-/OpenPLi-Image (z.B. openATV oder OpenPLi auf DM900/DM920). **Nicht** erhältlich für DreamOS, das eigene System von Dreambox (z.B. Dreambox One/Two) – es nutzt ein anderes Paketformat (.deb) und eine andere Software-Grundlage. Eine DreamOS-Fassung kommt vielleicht später, wenn Freiwillige mit so einer Box beim Testen helfen.

**Installation** – auf der Box per Telnet/SSH:
```
wget -qO- https://raw.githubusercontent.com/kaskadix/stream-player-releases/main/install.sh | sh
```
Danach die Oberfläche neu starten und Kaskadix-Player öffnen; der **Box-Check** zeigt, ob dem Image etwas fehlt. Von Hand: [`stream-player_latest_all.ipk`](https://raw.githubusercontent.com/kaskadix/stream-player-releases/main/packages/stream-player_latest_all.ipk) (immer die neueste Version) nach `/tmp` kopieren und über das Menü oder `opkg install /tmp/stream-player_latest_all.ipk` installieren. Neue Versionen findet Kaskadix-Player danach selbst (Menü **Update**).

**Sprachen:** Deutsch, Englisch, Italienisch, Französisch, Spanisch, Niederländisch, Polnisch, Türkisch (Anleitung auf Deutsch und Englisch).

**Anleitung:** im Plugin eingebaut unter `http://<Adresse der Box>:8098/anleitung`, mit Bildern.

**Testversionen (Beta):** Jede Box bekommt nur Versionen, die wir selbst getestet haben. **Testversionen sind offen für alle, die mithelfen möchten** – es braucht nur eine kurze Freigabe, damit niemand aus Versehen eine ungetestete Version bekommt: auf der Box MENU › Update und dort MENU drücken. Dort steht die Tester-Kennung deiner Box (sie verrät nichts über dich). Poste sie im Forenthema von Kaskadix-Player; nach der Freigabe kannst du dort auf Beta umstellen.

**Hilfe bei Problemen:** den **Diagnose-Bericht** öffnen (`http://<Adresse der Box>:8098/diagnose`, auch vom Handy) und im Forenthema des Plugins anhängen. Er enthält **keine** Zugangsdaten und nichts darüber, **was** du schaust.

**Rechtliches:** Kaskadix-Player ist ein Abspielprogramm und enthält keine Inhalte. Für die eingetragenen Quellen bist du selbst verantwortlich; Aufnahmen und Downloads nur für den privaten Gebrauch. Kostenlos und ohne Gewähr. **Lizenz:** Freeware, Copyright (c) 2026 Kaskadix, alle Rechte vorbehalten – kostenlos für den privaten Gebrauch, Weitergabe nur unverändert und kostenlos; alles Weitere nur mit Erlaubnis. Voller Text: `LICENSE.txt` im Plugin.

**Unterstützen:** Kaskadix-Player ist kostenlos und bleibt es – ohne Bezahl-Extras und ohne Werbung. Wer die Weiterentwicklung unterstützen möchte, kann mir auf **[ko-fi.com/kaskadix](https://ko-fi.com/kaskadix)** einen Kaffee spendieren (auf der Box: MENU › Kaskadix-Player unterstützen, mit QR-Code). Ganz freiwillig – danke!

**Dank** an das Team von MediathekViewWeb für die Erlaubnis, seine Suche zu nutzen, an OpenSubtitles, TMDB (mit JustWatch) und das Projekt iptv-org.
