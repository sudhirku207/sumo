"""Build the single-file Sumo (www/index.html) from web/index.html + web/wizard.html (wizard embedded as base64)."""
import base64, pathlib
here = pathlib.Path(__file__).parent
s = (here / 'index.html').read_text(encoding='utf-8')
w = base64.b64encode((here / 'wizard.html').read_bytes()).decode()
s = s.replace('<script>\n{', '<script type="text/plain" id="wizSrc">' + w + '</script>\n<script>\n{', 1)
(here.parent / 'www' / 'index.html').write_text(s, encoding='utf-8')
print('www/index.html', len(s))
