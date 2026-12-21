#!/usr/bin/env python3
"""Generator sitemap.xml untuk kedaimedia.com (GitHub Pages).

Dijalankan otomatis oleh .github/workflows/update-sitemap.yml setiap hari
(serta bisa dipicu manual). Sitemap dibangun dari daftar halaman di bawah;
tanggal <lastmod> tiap URL diambil dari commit git terakhir yang menyentuh
file halaman tersebut, sehingga selalu akurat tanpa perawatan manual.
"""
import os
import subprocess
import sys

BASE = 'https://kedaimedia.com'


def git_date(path):
    """Tanggal (YYYY-MM-DD) commit terakhir yang menyentuh file path."""
    try:
        out = subprocess.run(
            ['git', 'log', '-1', '--format=%cs', '--', path],
            capture_output=True, text=True, check=True
        ).stdout.strip()
        return out or None
    except subprocess.CalledProcessError:
        return None


# (file di repo, path URL, priority) — urutan mengikuti struktur situs
ENTRIES = [
    ('index.html', '/', 1.00),
    ('pemulihan-akun-sosmed/index.html', '/pemulihan-akun-sosmed/', 0.90),
    ('jasa-pembuatan-website/index.html', '/jasa-pembuatan-website/', 0.90),
    ('whatsapp-automation/index.html', '/whatsapp-automation/', 0.90),
    ('optimasi-sosial-media/index.html', '/optimasi-sosial-media/', 0.90),
    ('iklan-digital/index.html', '/iklan-digital/', 0.90),
    ('desain-grafis/index.html', '/desain-grafis/', 0.90),
    ('keamanan-akun/index.html', '/keamanan-akun/', 0.90),
    ('sistem-custom/index.html', '/sistem-custom/', 0.90),
    ('produk/index.html', '/produk/', 0.90),
    ('blog/index.html', '/blog/', 0.90),
]

# Artikel blog: file .html flat di blog/ — URL non-slash sesuai perilaku
# GitHub Pages untuk file (bukan direktori).
for fname in sorted(os.listdir('blog')):
    if fname.endswith('.html') and fname != 'index.html':
        ENTRIES.append((f'blog/{fname}', f'/blog/{fname[:-5]}', 0.80))

# Cluster layanan pemulihan akun
ENTRIES += [
    ('jasa-pemulihan-akun/index.html', '/jasa-pemulihan-akun/', 0.90),
    ('jasa-pemulihan-akun-facebook/index.html', '/jasa-pemulihan-akun-facebook/', 0.85),
    ('jasa-pemulihan-akun-instagram/index.html', '/jasa-pemulihan-akun-instagram/', 0.85),
    ('jasa-pemulihan-akun-tiktok/index.html', '/jasa-pemulihan-akun-tiktok/', 0.85),
    ('jasa-pemulihan-akun-google/index.html', '/jasa-pemulihan-akun-google/', 0.85),
    ('jasa-pemulihan-email/index.html', '/jasa-pemulihan-email/', 0.85),
]

lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
]
n_ok, n_skip = 0, 0
for path, url, prio in ENTRIES:
    if not os.path.exists(path):
        print(f'PERINGATAN: {path} tidak ditemukan, dilewati', file=sys.stderr)
        n_skip += 1
        continue
    lm = git_date(path)
    lines.append('')
    lines.append('<url>')
    lines.append(f'<loc>{BASE}{url}</loc>')
    if lm:
        lines.append(f'<lastmod>{lm}</lastmod>')
    lines.append(f'<priority>{prio:.2f}</priority>')
    lines.append('</url>')
    n_ok += 1
lines.append('')
lines.append('</urlset>')
lines.append('')

with open('sitemap.xml', 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(lines))
print(f'sitemap.xml dibuat: {n_ok} URL ({n_skip} dilewati)')
