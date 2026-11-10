import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/concepts_v5'
os.makedirs(out_dir, exist_ok=True)

# Format Kanvas: 256x256 per ikon, squircle rect x=8 y=8 width=240 height=240 rx=58 fill="#111111"
# Standar Sister Brand: #111111 background, #FFFFFF shape, 10px gap cut bila ada elemen mengambang.

# -------------------------------------------------------------
# KONSEP A: "The Fast-Forward Bubble" (Automated Speed DM)
# Balon chat squircle tebal dengan ruang negatif panah kembar / fast-forward (>>)
# Melambangkan otomasi instan balasan komentar ke DM secepat kilat.
# -------------------------------------------------------------
konsep_a_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Balon Chat Squircle + Ekor Halus -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="
    M62 66
    C62 53.8497 71.8497 44 84 44
    H172
    C184.15 44 194 53.8497 194 66
    V146
    C194 158.15 184.15 168 172 168
    H108
    L72 198
    C66.5 202.5 58 198.5 58 191
    V166
    C60.5 166.5 62 164 62 160
    V66
    Z
    M100 86
    L130 114
    L100 142
    H116
    L146 114
    L116 86
    H100
    Z
    M136 86
    L166 114
    L136 142
    H152
    L182 114
    L152 86
    H136
    Z
  " fill="#FFFFFF"/>
</svg>'''

# -------------------------------------------------------------
# KONSEP B: "The Dispatch Flight" (Negative Space Paper Plane / DM Direct)
# Balon chat squircle kokoh dengan ruang negatif pesawat kertas melesat diagonal 45°
# Ikon klasik direct message yang dipahat dalam geometri solid.
# -------------------------------------------------------------
konsep_b_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Bodi Balon Chat Utama -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="
    M64 66
    C64 53.8497 73.8497 44 86 44
    H170
    C182.15 44 192 53.8497 192 66
    V146
    C192 158.15 182.15 168 170 168
    H112
    L76 198
    C70 203 62 198.5 62 191
    V166
    C63 166 64 164 64 160
    V66
    Z
    M164 78
    L92 110
    L126 124
    L142 154
    L164 78
    Z
    M126 124
    L148 94
    L134 127
    Z
  " fill="#FFFFFF"/>
  <!-- Floating Badge Aksen khas PushNotif di kanan atas -->
  <rect x="180" y="38" width="34" height="34" rx="12" fill="#FFFFFF" stroke="#111111" stroke-width="8"/>
</svg>'''

# -------------------------------------------------------------
# KONSEP C: "The Two-Pill Bridge" (Comment to DM Interlock)
# Dua baris pesan kapsul horizontal yang saling mengunci:
# Kapsul atas (Komentar) + Kapsul bawah (DM balasan) yang bersambung membentuk dialog
# Sangat arsitektural, minimalis, dan elegan.
# -------------------------------------------------------------
konsep_c_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Kapsul Komentar (Kiri Atas) -->
  <path d="
    M56 82
    C56 67.6406 67.6406 56 82 56
    H150
    C164.359 56 176 67.6406 176 82
    C176 96.3594 164.359 108 150 108
    H82
    C67.6406 108 56 96.3594 56 82
    Z
  " fill="#FFFFFF"/>
  <!-- Kapsul DM (Kanan Bawah) dengan Ekor Chat -->
  <path d="
    M106 148
    C106 133.641 117.641 122 132 122
    H174
    C188.359 122 200 133.641 200 148
    C200 162.359 188.359 174 174 174
    H130
    L102 196
    C97.5 199.5 91 196 91 190
    V170
    C99.5 167 106 158.5 106 148
    Z
  " fill="#FFFFFF"/>
  <!-- Titik Elipsis Negatif di Kapsul Atas -->
  <circle cx="92" cy="82" r="6" fill="#111111"/>
  <circle cx="116" cy="82" r="6" fill="#111111"/>
  <circle cx="140" cy="82" r="6" fill="#111111"/>
  <!-- Simbol Panah DM Negatif di Kapsul Bawah -->
  <path d="M146 140L162 148L146 156V140Z" fill="#111111"/>
</svg>'''

# -------------------------------------------------------------
# KONSEP D: "The Architectural 'DM' Monogram"
# Huruf D tebal di kiri menyatu dengan huruf M di kanan,
# Membentuk siluet squircle proporsional dengan aksen badge PushNotif di kanan atas.
# -------------------------------------------------------------
konsep_d_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Huruf D (Tiang vertikal + Lengkungan Luar & Dalam) -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="
    M56 60
    C56 53.3726 61.3726 48 68 48
    H110
    C132.091 48 150 65.9086 150 88
    V144
    C150 166.091 132.091 184 110 184
    H68
    C61.3726 184 56 178.627 56 172
    V60
    Z
    M88 80
    V152
    H108
    C121.255 152 132 141.255 132 128
    V104
    C132 90.7452 121.255 80 108 80
    H88
    Z
  " fill="#FFFFFF"/>
  <!-- Sayap M di Kanan (Arsitektural Monolit) -->
  <path d="
    M160 92
    V172
    C160 178.627 165.373 184 172 184
    C178.627 184 184 178.627 184 172
    V92
    C184 85.3726 178.627 80 172 80
    C165.373 80 160 85.3726 160 92
    Z
  " fill="#FFFFFF"/>
  <!-- Floating Badge PushNotif Sister Cutout -->
  <rect x="174" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

cairosvg.svg2png(bytestring=konsep_a_svg.encode('utf-8'), write_to=f"{out_dir}/konsep_a.png")
cairosvg.svg2png(bytestring=konsep_b_svg.encode('utf-8'), write_to=f"{out_dir}/konsep_b.png")
cairosvg.svg2png(bytestring=konsep_c_svg.encode('utf-8'), write_to=f"{out_dir}/konsep_c.png")
cairosvg.svg2png(bytestring=konsep_d_svg.encode('utf-8'), write_to=f"{out_dir}/konsep_d.png")
print("Semua SVG individu berhasil dibuat!")
