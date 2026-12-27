#!/usr/bin/env python3
"""Запускать перед каждым коммитом: python3 tools/stamp.py
Дописывает к css/js в index.html и de/index.html версию ?v=<хеш содержимого>.
Файл изменился -> изменился адрес -> браузер не берёт старую копию из кэша."""
import hashlib, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
def stamp(m):
    h = hashlib.sha256((root / m[2]).read_bytes()).hexdigest()[:8]
    return f'{m[1]}{m[2]}?v={h}"'
for page in ('index.html', 'de/index.html'):
    p = root / page
    s = p.read_text(encoding='utf-8')
    s, n = re.subn(r'((?:href|src)="(?:\./|\.\./))(assets/(?:css|js)/[\w.-]+)(?:\?v=\w+)?"', stamp, s)
    assert n == 3, (page, n)
    p.write_text(s, encoding='utf-8')
    print(page, 'ok')
