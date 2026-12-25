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

STREAMS = [
	("CH", "Canal 9", "https://livehd.vedge.infomaniak.com/livecast/livehd/master.m3u8"),
	("CH", "Canal Alpha NE", "https://canalalpha.vedge.infomaniak.com/livecast/ik:canalalpha/playlist.m3u8"),
	("CH", "Canal Alpha JU", "https://canalalphaju.vedge.infomaniak.com/livecast/ik:canalalphaju/playlist.m3u8"),
	("CH", "Leman Bleu", "https://livevideo.infomaniak.com/streaming/livecast/naxoo/playlist.m3u8"),
	("CH", "TeleTicino", "https://vstream-cdn.ch/hls/teleticino.m3u8"),
	("CH", "Tele M1", "https://cdnapisec.kaltura.com/p/1719221/sp/171922100/playManifest/entryId/1_ljzy3evp/format/applehttp/protocol/https/a.m3u8"),
	("CH", "TVM3", "https://livevideo.infomaniak.com/streaming/livecast/tvm3/playlist.m3u8"),
	("CH", "Rhone TV", "https://edge14.vedge.infomaniak.com/livecast/ik:rhonetv/manifest.m3u8"),
	("CH", "Meteonews", "https://streaming.meteonews.net/hls/stream.m3u8"),
	("CH", "RTS Info", "https://rtsinfo-d.akamaized.net/out/v1/2b7ae2e1ba3f43c6aba15bced153baf5/index.m3u8"),
	("PA", "Bundestag 1", "https://bttv-live-z.r53.cdn.tv1.eu/13014bundestag-hk1/_definst_/live/video/hk1_de.smil/playlist.m3u8"),
	("PA", "Bundestag 1b", "https://cldf-hlsgw.r53.cdn.tv1.eu/1000153copo/hk1.m3u8"),
	("PA", "Bundestag 2", "https://bttv-live-z.r53.cdn.tv1.eu/13014bundestag-hk2/_definst_/live/video/hk2_de.smil/playlist.m3u8"),
	("PA", "Bundestag 3", "https://bttv-live-z.r53.cdn.tv1.eu/13014bundestag-hk3/_definst_/live/video/hk3_de.smil/playlist.m3u8"),
	("PA", "EbS", "https://streams.prd.commavservices.eu/live/ebs/index.m3u8"),
	("PA", "EbS+", "https://streams.prd.commavservices.eu/live/ebsplus/index.m3u8"),
]

PAGES = [
	("TeleZueri", "https://www.telezueri.ch/live"),
	("TeleBaern", "https://www.telebaern.tv/live"),
	("Tele M1", "https://www.telem1.ch/live"),
	("Telebasel", "https://telebasel.ch/live"),
	("Tele 1", "https://www.tele1.ch/live"),
	("TVO", "https://www.tvo-online.ch/live"),
	("Tele Top", "https://www.toponline.ch/tele-top/live"),
	("TV Suedostschweiz", "https://www.suedostschweiz.ch/tv"),
	("La Tele", "https://www.latele.ch/live"),
	("TeleBielingue", "https://www.telebielingue.ch/de/live"),
	("Parlament NR", "https://live.parlament.ch/content?externalid=-1"),
	("Parlament NR de", "https://live.parlament.ch/content?externalid=-2"),
	("Parlament SR", "https://live.parlament.ch/content?externalid=-5"),
	("ESA One", "https://watch.esa.int/one/"),
	("ESA Two", "https://watch.esa.int/two/"),
	("ESA Three", "https://watch.esa.int/three/"),
]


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
	for name, url in PAGES:
		try:
			code, final, text = get(url)
		except Exception as e:
			say("%-18s FEHLER %s" % (name, str(e)[:70]))
			continue
		found = []
		for m in re.findall(r"https?:[^\"'\s<>]+?\.m3u8[^\"'\s<>]*", text.replace("\\/", "/"))[:4]:
			found.append(m[:160])
		ids = sorted(set(re.findall(r"entry_?[iI]d[\"'=:\s]+[\"']?([01]_[a-z0-9]{8})", text)))[:4]
		if ids:
			found.append("kaltura " + " ".join(ids))
		for word in ("youtube.com/embed", "youtube-nocookie", "player.vimeo", "livestream.com", "jwplayer", "bitmovin", "brightcove", "kaltura", "widevine", "drm"):
			if word in text.lower():
				found.append("[" + word + "]")
		say("%-18s HTTP %d %s" % (name, code, " | ".join(found) if found else "nichts gefunden"))
	try:
		with open("/tmp/kp-probe.txt", "w") as f:
			f.write("\n".join(OUT) + "\n")
		print("-> gespeichert in /tmp/kp-probe.txt")
	except Exception:
		pass


if __name__ == "__main__":
	main()
