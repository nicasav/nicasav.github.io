"""Move an app from "coming soon" to "out now" and rebuild the site.
python3 tools/yayinda.py <id> <App Store id> <bg> <fg> <screenshot tr> <screenshot en> "<kind tr>" "<kind en>" "<text tr>" "<text en>"
"""
import json, subprocess, sys
i, ios, bg, fg, s_tr, s_en, k_tr, k_en, t_tr, t_en = sys.argv[1:11]
p = 'tools/apps.json'
D = json.load(open(p, encoding='utf8'))
for g in ('games', 'apps'):
    a = next((x for x in D[g] if x['id'] == i), None)
    if a:
        D[g].remove(a)
        break
else:
    sys.exit(f'{i} is not in the coming-soon list')
for l, s in (('tr', s_tr), ('en', s_en)):
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '80', '--resampleWidth', '400', s, '--out', f'assets/shots/{i}-{l}.jpg'], check=True, stdout=subprocess.DEVNULL)
D['live'].append({'id': i, 'bg': bg, 'fg': fg, 'ios': ios, 'site': i + '/', 'shot': i + '-{l}.jpg',
                  'tr': [a['tr'][0], k_tr, a['tr'][1], t_tr], 'en': [a['en'][0], k_en, a['en'][1], t_en]})
json.dump(D, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, 'tools/build.py'], check=True)
