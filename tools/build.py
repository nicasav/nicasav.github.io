"""Builds index.html (Turkish) and en/index.html (English) from tools/apps.json.
When a game goes live, move it from "games"/"apps" to "live" and run: python3 tools/build.py"""
import json, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((R / 'tools/apps.json').read_text('utf-8'))
CSS = (R / 'tools/style.css').read_text('utf-8')
e = html.escape
SITE = 'https://nicasav.github.io/'
T = {
 'tr': dict(title='Nidai Çağrı Savran | Mobil oyunlar ve uygulamalar', role='Mobil oyunlar ve uygulamalar',
   intro='Parti oyunlarından bulmacalara, çocuk oyunlarından günlük hayatı kolaylaştıran uygulamalara kadar yaptığım her şey burada.',
   live='Yayında', soon='Yakında', n_live='uygulama şu anda indirilebilir', n_soon='yeni oyun ve uygulama yolda',
   live_h='Şimdi indirebileceklerin', soon_h='Sırada bunlar var', soon_p='Bunlar hazırlanıyor. Çıktıkça App Store bağlantıları buraya eklenecek.',
   games='Oyunlar', apps='Uygulamalar', ios="App Store'da aç", android="Google Play'de aç", help='Destek',
   other='English', other_l='en', skip='İçeriğe geç', phone='Ana ekranda uygulamaların simgeleri', top='Başa dön', shot='ekran görüntüsü'),
 'en': dict(title='Nidai Çağrı Savran | Mobile games and apps', role='Mobile games and apps',
   intro='From party games and puzzles to kids\' games and apps for everyday life, everything I make is here.',
   live='Out now', soon='Coming soon', n_live='apps you can download today', n_soon='new games and apps on the way',
   live_h='Ready to download', soon_h='Next in line', soon_p='These are in the works. App Store links will appear here as each one is released.',
   games='Games', apps='Apps', ios='Open in App Store', android='Open in Google Play', help='Support',
   other='Türkçe', other_l='tr', skip='Skip to content', phone='App icons on a home screen', top='Back to top', shot='screenshot'),
}
def page(l):
    t = T[l]; p = '' if l == 'tr' else '../'
    soon = D['games'] + D['apps']
    ic = lambda a, c='', lazy=True: f'<img class="ic {c}" src="{p}assets/icons/{a["id"]}.jpg" width="96" height="96" alt=""{" loading=lazy" if lazy else ""}>'
    store = lambda a: f'https://apps.apple.com/{"tr/" if l == "tr" else ""}app/id{a["ios"]}'
    def tile(a, live):
        n = e(a[l][0])
        return f'<a href="#{a["id"]}"{"" if live else " class=w"}>{ic(a, lazy=False)}<span>{n}</span></a>'
    def card(a):
        n, kind, line, text = map(e, a[l]); w, h = (400, 184) if a.get('wide') else (400, 869)
        links = f'<a class="btn" href="{store(a)}">{t["ios"]}</a>'
        if a.get('android'): links += f'<a class="btn" href="https://play.google.com/store/apps/details?id={a["android"]}&amp;hl={l}">{t["android"]}</a>'
        if a.get('site'): links += f'<a class="sub" href="{p}{a["site"]}">{t["help"]}</a>'
        return (f'<article id="{a["id"]}" class="{"wide" if a.get("wide") else "tall"}" style="--b:{a["bg"]};--f:{a["fg"]}"><div class="tx">{ic(a)}'
          f'<h3>{n}</h3><p class="kind">{kind}</p><p class="line">{line}</p><p>{text}</p><p class="links">{links}</p></div>'
          f'<div class="sh"><img src="{p}assets/shots/{a["shot"].format(l=l)}" width="{w}" height="{h}" alt="{n} {t["shot"]}" loading=lazy></div></article>')
    row = lambda a: f'<li id="{a["id"]}">{ic(a)}<div><h4>{e(a[l][0])}</h4><p>{e(a[l][1])}</p></div><b>{t["soon"]}</b></li>'
    # First visit only: send non-Turkish browsers to the English page. The language link stores the choice.
    pick = "<script>try{if(!localStorage.lang&&!/^tr/i.test(navigator.language)&&!location.hash)location.replace('en/')}catch(e){}</script>" if l == 'tr' else ''
    return f'''<!doctype html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title><meta name="description" content="{e(t["intro"])}">{pick}
<link rel="canonical" href="{SITE}{"" if l == "tr" else "en/"}"><link rel="alternate" hreflang="tr" href="{SITE}"><link rel="alternate" hreflang="en" href="{SITE}en/"><link rel="alternate" hreflang="x-default" href="{SITE}en/">
<meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{e(t["intro"])}"><meta property="og:type" content="website"><meta name="theme-color" content="#ffc62b">
<link rel="icon" href="{p}assets/icons/fakeout.jpg">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gabarito:wght@500;700;800&display=swap">
<style>{CSS}</style></head><body id="top">
<a class="skip" href="#live">{t["skip"]}</a>
<header class="band"><nav><a href="#live">{t["live"]}</a><a href="#soon">{t["soon"]}</a><a class="lang" lang="{t["other_l"]}" hreflang="{t["other_l"]}" href="{"en/" if l == "tr" else "../"}" onclick="try{{localStorage.lang='{t["other_l"]}'}}catch(e){{}}">{t["other"]}</a></nav>
<div class="hero"><div><h1>Nidai Çağrı Savran</h1><p class="role">{t["role"]}</p><p class="intro">{e(t["intro"])}</p>
<p class="nums"><a href="#live"><strong>{len(D["live"])}</strong> {t["n_live"]}</a><a href="#soon"><strong>{len(soon)}</strong> {t["n_soon"]}</a></p></div>
<div class="phone" role="group" aria-label="{t["phone"]}"><div class="scr"><p>{t["live"]}</p><div class="g">{"".join(tile(a, 1) for a in D["live"])}</div><p>{t["soon"]}</p><div class="g s">{"".join(tile(a, 0) for a in soon)}</div></div></div></div></header>
<main><section id="live" class="band"><h2>{t["live_h"]}</h2><div class="cards">{"".join(map(card, D["live"]))}</div></section>
<section id="soon" class="band"><h2>{t["soon_h"]}</h2><p class="lead">{t["soon_p"]}</p><h3>{t["games"]}</h3><ul>{"".join(map(row, D["games"]))}</ul><h3>{t["apps"]}</h3><ul>{"".join(map(row, D["apps"]))}</ul></section></main>
<footer class="band"><p><strong>Nidai Çağrı Savran</strong><br>A114 Games</p><a href="#top">{t["top"]}</a></footer>
</body></html>
'''
for l, f in (('tr', 'index.html'), ('en', 'en/index.html')):
    (R / f).write_text(page(l), 'utf-8')
print('ok', len(D['live']), 'live,', len(D['games']) + len(D['apps']), 'soon')
