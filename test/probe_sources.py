# -*- coding: utf-8 -*-
"""Kaskadix-Player: Pruefung neuer freier Live-Quellen (nur lesen, sendet nichts).

Aufruf auf der Box:
  wget -O /tmp/probe.py https://raw.githubusercontent.com/kaskadix/stream-player-releases/main/test/probe_sources.py && python3 /tmp/probe.py

Teil A prueft Stream-Adressen (erreichbar? verschluesselt? Aufloesung?).
Teil B sucht auf den Webseiten der Sender nach Stream-Adressen.
Ergebnis auch in /tmp/kp-probe.txt.
"""

import re
import ssl
import sys
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64; rv:136.0) Gecko/20100101 Firefox/136.0"
CTX = ssl.create_default_context()
OUT = []

KALTURA = "https://cdnapisec.kaltura.com/p/1719221/sp/171922100/playManifest/entryId/%s/format/applehttp/protocol/https/a.m3u8"

STREAMS = [
	("CH", "TeleBaern", KALTURA % "1_8x50mks0"),
	("PA", "Parlament NR", "https://sc-par-lb-01.akamaized.net/par-dvr/_definst_/aff6577ee8960d06b533389219d9292f/manifest.m3u8"),
	("PA", "Parlament NR de", "https://sc-par-lb-01.akamaized.net/par-dvr/_definst_/4dec472727f68755ada82205a768ac36/manifest.m3u8"),
	("PA", "Parlament SR", "https://sc-par-lb-01.akamaized.net/par-dvr/_definst_/a60240fc27dd1ec353e98b16ab4c8b19/manifest.m3u8"),
	("PA", "Bundestag 1b", "https://cldf-hlsgw.r53.cdn.tv1.eu/1000153copo/hk1.m3u8"),
]

# CH-Media-Sender: Seiten nach Kaltura-Nummern durchsuchen und diese pruefen
PAGES = []
for name, host in (("TeleZueri", "www.telezueri.ch"), ("TeleBaern", "www.telebaern.tv"), ("Tele M1", "www.telem1.ch"),
		("Tele 1", "www.tele1.ch"), ("TVO", "www.tvo-online.ch"), ("Telebasel", "telebasel.ch")):
	for path in ("/", "/live", "/livestream", "/tv/live", "/live-tv"):
		PAGES.append((name, "https://" + host + path))
for n in ("-1", "-2", "-3", "-4", "-5"):
	PAGES.append(("Parlament " + n, "https://live.parlament.ch/content?externalid=" + n))


def say(line):
	print(line)
	OUT.append(line)


def get(url, limit=400000):
	req = urllib.request.Request(url, headers={"User-Agent": UA})
	with urllib.request.urlopen(req, timeout=12, context=CTX) as r:
		return r.getcode(), r.geturl(), r.read(limit).decode("utf-8", "replace")


def check(url):
	"""-> Kurzbefund einer HLS-Adresse."""
	code, final, text = get(url)
	if "#EXTM3U" not in text:
		return "kein HLS (HTTP %d)" % code
	info = []
	if "#EXT-X-STREAM-INF" in text:
		res = [int(h) for h in re.findall(r"RESOLUTION=\d+x(\d+)", text)]
		info.append("%d Stufen, max %sp" % (text.count("#EXT-X-STREAM-INF"), max(res) if res else "?"))
		if "TYPE=AUDIO" in text and "URI=" in text:
			info.append("Ton eigene Spur")
		first = [l for l in text.splitlines() if l and not l.startswith("#")]
		if first:
			code2, _f, media = get(urllib.parse.urljoin(final, first[0].strip()))
			text = media
	if "#EXT-X-KEY" in text and "METHOD=NONE" not in text:
		m = re.search(r"METHOD=([A-Z0-9-]+)", text)
		info.append("VERSCHLUESSELT %s" % (m.group(1) if m else ""))
	if "#EXT-X-MAP" in text:
		info.append("fMP4")
	if "#EXT-X-ENDLIST" in text:
		info.append("kein Live (Ende)")
	return "OK " + ", ".join(info) if info else "OK"


def main():
	say("== A: Streams ==")
	for grp, name, url in STREAMS:
		try:
			say("%s %-16s %s" % (grp, name, check(url)))
		except Exception as e:
			say("%s %-16s FEHLER %s" % (grp, name, str(e)[:70]))
	say("== B: Webseiten ==")
	ids = {}
	for name, url in PAGES:
		try:
			code, final, text = get(url)
		except Exception as e:
			say("%-14s %-34s FEHLER %s" % (name, url.split("//")[1][:34], str(e)[:50]))
			continue
		text = text.replace("\\u002F", "/").replace("\\/", "/")
		found = sorted(set(re.findall(r"entry_?[iI]d[/\"':=\s]+([01]_[a-z0-9]{8})", text)))
		m3u = sorted(set(re.findall(r"https?:[^\"'\s<>]+?\.m3u8", text)))[:3]
		for i in found:
			ids.setdefault(i, name)
		say("%-14s %-34s HTTP %d -> %s ids=%s %s" % (name, url.split("//")[1][:34], code, final.split("//")[1][:40], ",".join(found) or "-", " ".join(m3u)))
	say("== C: gefundene Kaltura-Nummern ==")
	for i, name in sorted(ids.items()):
		try:
			say("%-10s %s %s" % (name, i, check(KALTURA % i)))
		except Exception as e:
			say("%-10s %s FEHLER %s" % (name, i, str(e)[:70]))
	try:
		with open("/tmp/kp-probe.txt", "w") as f:
			f.write("\n".join(OUT) + "\n")
		print("-> gespeichert in /tmp/kp-probe.txt")
	except Exception:
		pass


if __name__ == "__main__":
	main()
