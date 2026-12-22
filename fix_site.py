from pathlib import Path
import re, shutil, sys

root = Path(__file__).resolve().parent
index = root / 'index.html'
logo_src = root / 'intizamli-logo-fixed.png'

if not index.exists():
    print('QATE: index.html tabılmadı. Bul fayldı GitHub repository ZIP papkasınıń ishine salıp qayta isletiń.')
    sys.exit(1)
if not logo_src.exists():
    print('QATE: intizamli-logo-fixed.png faylı tabılmadı.')
    sys.exit(1)

html = index.read_text(encoding='utf-8')
old_logo = 'assets/intizamli-logo-transparent.png'
logo_count = html.count(old_logo)
if logo_count != 3:
    print(f'QATE: Kútilgen 3 logo siltemesi emes, {logo_count} tabıldı. Fayl ózgertilmedi.')
    sys.exit(1)

widget_pattern = re.compile(
    r'\n?\s*<script\s+type="text/javascript"\s+src="https://s3\.tradingview\.com/external-embedding/embed-widget-advanced-chart\.js"\s+async>\s*\{.*?\}\s*</script>\s*',
    re.DOTALL,
)
html, widget_count = widget_pattern.subn('\n', html)
if widget_count != 1:
    print(f'QATE: Footerden keyingi qosımsha TradingView skripti boyınsha {widget_count} blok tabıldı. Fayl ózgertilmedi.')
    sys.exit(1)

html = html.replace(old_logo, './intizamli-logo-fixed.png?v=20261222')
html = html.replace('<link rel="icon" href="favicon.png" type="image/png">',
                    '<link rel="icon" href="./intizamli-logo-fixed.png?v=20261222" type="image/png">')

if 'embed-widget-advanced-chart.js' in html:
    print('QATE: qosımsha TradingView skripti faylda qalǵan. Fayl ózgertilmedi.')
    sys.exit(1)
if html.count('./intizamli-logo-fixed.png?v=20261222') != 4:
    print('QATE: Logo siltemeleri tolıq jańalanbadı. Fayl ózgertilmedi.')
    sys.exit(1)

backup = root / 'index.before-intizamli-fix.html'
if not backup.exists():
    shutil.copy2(index, backup)
index.write_text(html, encoding='utf-8', newline='')
print('TAYAR!')
print('• index.html ishindegi 3 logo siltemesi dúzetildi.')
print('• Brauzer belgisi original logoǵa almastırıldı.')
print('• Footerden keyingi qosımsha TradingView terminali alıp taslandı.')
print('• Bas bettegi XAUUSD terminali saqlandı.')
print('• Aldınǵı nusqa index.before-intizamli-fix.html atı menen saqlandı.')
