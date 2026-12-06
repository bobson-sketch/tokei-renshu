"""index.html に出てくる字だけの Zen Maru Gothic（500/700/900）を Google Fonts から取り直す。
使い方: python3 build-fonts.py"""
import re, urllib.parse, urllib.request
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
s = open("index.html", encoding="utf-8").read()
chars = "".join(sorted(set(c for c in s if ord(c) > 126) | set(chr(i) for i in range(32, 127))))
url = "https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap&text=" + urllib.parse.quote(chars)
css = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA})).read().decode()
out = []
for b in re.findall(r"@font-face\s*{(.*?)}", css, re.S):
    w = re.search(r"font-weight:\s*(\d+)", b).group(1)
    u = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", b).group(1)
    data = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA})).read()
    assert data[:4] == b"wOF2"
    open(f"fonts/ZenMaruGothic-{w}.woff2", "wb").write(data)
    out.append(f'@font-face{{font-family:"Zen Maru Gothic";font-style:normal;font-weight:{w};font-display:swap;src:url(ZenMaruGothic-{w}.woff2) format("woff2")}}')
    print(f"ZenMaruGothic-{w}.woff2 {len(data)} bytes")
assert len(out) == 3
open("fonts/fonts.css", "w").write("\n".join(out) + "\n")
print(f"{len(chars)} 字でフォントを作り直した")
