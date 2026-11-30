# Stream-Player – Installationspakete

Hier liegen die fertigen Installationspakete (IPK) des Enigma2-Plugins **Stream-Player** für Linux-Boxen mit openATV und anderen aktuellen Python-3-Images.

Stream-Player spielt Live-TV aus eigenen Listen ab, fasst gleiche Sender zusammen und wechselt bei Ausfällen automatisch auf einen Ersatz-Stream. Das Plugin bringt keine Senderlisten mit; jeder trägt seine eigenen Quellen ein.

> **Status:** Testversion in Entwicklung. Noch nicht für den allgemeinen Gebrauch gedacht.

## Installation

**Am einfachsten** – auf der Box per Telnet/SSH (lädt immer die neueste Version, prüft die Datei und installiert sie):
```
wget -qO- https://raw.githubusercontent.com/kaskadix/stream-player-releases/main/install.sh | sh
```
Danach die Oberfläche der Box neu starten und Stream-Player öffnen – der **Box-Check** zeigt, ob dem Image noch etwas fehlt, und installiert es auf Wunsch.

**Oder von Hand:**

1. Das neueste Paket aus dem Ordner [`packages`](packages) herunterladen.
2. Die Datei nach `/tmp` auf der Box kopieren (z.B. per FTP).
3. Auf der Box installieren – über das Menü (lokale Erweiterungen installieren) oder per SSH:
   ```
   opkg install /tmp/enigma2-plugin-extensions-streamplayer_*.ipk
   ```

Danach findet Stream-Player neue Versionen selbst (Menüpunkt **Update**) und installiert sie per Knopfdruck.

## Platzbedarf

- **Plugin:** etwa **7 MB** im internen Speicher (Flash) der Box – rund 3 MB Dateien plus der von Python übersetzte Code. Die Installation prüft vorher, ob genug Platz frei ist, und bricht sonst mit einer klaren Meldung ab (nichts wird halb installiert).
- **Einstellungen und Listen:** wenige hundert KB unter `/etc/enigma2/streamplayer`.
- **Zwischenspeicher** für Senderlogos, Poster und Film-Infos: auf Festplatte, USB-Stick oder NAS (nie im Flash), höchstens rund 300 MB; die IMDb-Bewertungen (falls eingeschaltet) brauchen zusätzlich etwa 10 MB.
- **Aufnahmen, Downloads, Replay:** nur im gewählten Ordner auf Festplatte, USB oder NAS – nie im internen Speicher.

## Voraussetzungen

| Was | Wofür | Nötig? |
| --- | --- | --- |
| Image, dessen Oberfläche (Enigma2) Python 3 nutzt (z.B. openATV 7.x/8.x) – **nicht** VTi (Enigma2 dort noch Python 2.7) | Stream-Player selbst | ja |
| GStreamer | Abspielen | in jedem Image enthalten |
| ServiceApp mit exteplayer3 | stabilere Wiedergabe | empfohlen |
| WireGuard: Kernel-Modul + `wireguard-tools` | VPN-Tunnel | nur für VPN |

ServiceApp und exteplayer3 (per Telnet/SSH, danach Oberfläche neu starten):
```
opkg update
opkg install enigma2-plugin-systemplugins-serviceapp exteplayer3
```

WireGuard für VPN-Tunnel – am einfachsten auf der Box über **MENU › VPN-Tunnel › MENU › WireGuard installieren**. Von Hand:
```
opkg update
opkg list "kernel-module-wireguard*"
opkg install kernel-module-wireguard-<Name aus der Liste> wireguard-tools
modprobe wireguard && echo "MODUL OK"; wg --version
```
Das Kernel-Modul heisst je nach Box mit Kernel-Version (z.B. `kernel-module-wireguard-4.1.20-1.9`).

**Achtung:** Auf einer Testbox (VU+ Duo 4K Lite, openATV 7.6) wurde beim Installieren das Programm `ip` beschädigt (`/sbin/ip.iproute2` war danach 0 Bytes gross); nach dem nächsten Neustart hatte die Box kein Netzwerk mehr. Nach dem Installieren deshalb prüfen: `ls -l /sbin/ip.iproute2` darf nicht 0 Bytes zeigen – sonst `opkg install --force-reinstall iproute2-ip`. Stream-Player warnt im Bereich VPN-Tunnel, wenn er das entdeckt. Reparatur ohne Netzwerk: Anleitung, Kapitel 12. Bietet das Image kein solches Paket an, gehen VPN-Tunnel auf dieser Box nicht. Stream-Player bringt keine VPN-Zugänge mit; man braucht ein eigenes Konto bei einem Anbieter mit WireGuard.

Die ausführliche, bebilderte Anleitung ist im Plugin eingebaut: `http://<Adresse der Box>:8098/anleitung` (Kapitel 1 «Was die Box braucht», Kapitel 8 «VPN-Tunnel»).

## Inhalt dieses Projekts

| Datei | Zweck |
| --- | --- |
| `latest.json` | Angaben zur neuesten Version (Versionsnummer, Download-Adresse, Prüfsumme, Neuerungen). Wird vom Plugin gelesen. |
| `packages/` | Alle veröffentlichten Pakete |
| `CHANGELOG.md` | Neuerungen je Version |

## Quellen und Dank

- Untertitel: [Subtitles provided by OpenSubtitles.com](https://opensubtitles.com) – funktioniert ohne Einrichten (5 Untertitel pro Tag); mit eigenem Gratis-Konto mehr.
- Film- und Serien-Infos: [TMDB](https://www.themoviedb.org) (This product uses the TMDB API but is not endorsed or certified by TMDB.)
- Angaben zu Streamingdiensten («Wo läuft das?»): [JustWatch](https://www.justwatch.com) über TMDB


## Rechtliche Hinweise / Legal notice

**Deutsch.** Stream-Player ist ein Abspielprogramm. Es enthält und vertreibt keine Sender, Filme, Serien oder Listen und ist mit keinem Anbieter verbunden; mitgeliefert sind nur Verweise auf öffentlich und frei zugängliche Angebote (z.B. Mediatheken öffentlich-rechtlicher Sender). Für die Quellen, die du einträgst, bist du selbst verantwortlich: Verwende nur Quellen, zu deren Nutzung du berechtigt bist, und beachte die Gesetze deines Landes und die Nutzungsbedingungen der Anbieter – auch zu Aufnahmen, Downloads und VPN. Aufnahmen und Downloads sind nur für den privaten Gebrauch. Stream-Player wird kostenlos und ohne jede Gewähr bereitgestellt; die Nutzung erfolgt auf eigenes Risiko, eine Haftung ist ausgeschlossen, soweit gesetzlich zulässig. Stream-Player sendet keine Nutzungsdaten an den Entwickler. Genannte Marken gehören ihren Inhabern; Stream-Player ist von diesen weder unterstützt noch geprüft. Der Jugendschutz ist eine Hilfe, kein Ersatz für die Aufsicht durch Erwachsene.

**English.** Stream-Player is a media player. It contains and distributes no channels, films, series or playlists and is not affiliated with any provider; it only ships references to publicly and freely available services (e.g. public broadcasters' media libraries). You are responsible for the sources you add: use only sources you are entitled to use, and respect the laws of your country and the providers' terms - including for recordings, downloads and VPN. Recordings and downloads are for private use only. Stream-Player is provided free of charge and without any warranty; use it at your own risk, liability is excluded to the extent permitted by law. Stream-Player sends no usage data to the developer. Trademarks belong to their owners; Stream-Player is not endorsed or certified by them. Parental controls are an aid, not a substitute for adult supervision.

## Lizenz / Licence

Stream-Player ist **Freeware** – Copyright (c) 2026 Kaskadix, alle Rechte vorbehalten. Kostenlos für den privaten, nicht-kommerziellen Gebrauch; Weitergabe nur unverändert und kostenlos. Verändern, Verkaufen, Bündeln mit Bezahlangeboten, Aufnahme in Images, Paket-Feeds oder Plugin-Sammlungen und Übernahme von Code nur mit schriftlicher Erlaubnis von Kaskadix. Voller Text: `LICENSE.txt` im Plugin (`/usr/lib/enigma2/python/Plugins/Extensions/StreamPlayer/LICENSE.txt`).

Stream-Player is **freeware** – Copyright (c) 2026 Kaskadix, all rights reserved. Free for private, non-commercial use; may only be passed on unmodified and free of charge. Modifying, selling, bundling with paid offers, inclusion in images, package feeds or plugin collections and reuse of code only with written permission from Kaskadix. Full text: `LICENSE.txt` inside the plugin.
