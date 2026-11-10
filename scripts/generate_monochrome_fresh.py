import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/monochrome_fresh'
os.makedirs(out_dir, exist_ok=True)

# Parameter Standar PushNotif DNA:
# Canvas: 256 x 256
# Squircle: rect x=8 y=8 width=240 height=240 rx=58 fill="#111111"
# Geometry Color: Pure White #FFFFFF
# Gap/Cutout: 10px (menggunakan background color #111111 atau stroke-width=10)

# ====================================================================
# KONSEP 1: THE DISPATCH ARROW BUBBLE (Panah Langsung dalam Balon Obrolan)
# Simbol balon chat squircle tunggal yang solid dan tebal, dengan rongga
# negatif panah geometris yang melesat ke kanan (Direct Message / Instant Dispatch).
# ====================================================================
svg_1 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Balon Chat Solid -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="
    M 56 64
    C 56 50.745 66.745 40 80 40
    H 176
    C 189.255 40 200 50.745 200 64
    V 152
    C 200 165.255 189.255 176 176 176
    H 104
    L 66 208
    C 60 213 52 208.7 52 201
    V 173
    C 53.5 171.5 56 167 56 160
    Z
    M 100 84
    L 142 108
    L 100 132
    Z
    M 134 84
    L 176 108
    L 134 132
    Z
  " fill="#FFFFFF"/>
</svg>'''

# ====================================================================
# KONSEP 2: THE DIALOGUE OVERLAP (Dua Balon Percakapan Bertumpuk dengan Celah Presisi 10px)
# Dua siluet balon chat geometris murni: balon utama di depan, balon kedua di belakang
# dipisahkan oleh celah garis hitam 10px. Melambangkan interaksi 2 arah (Komentar & DM).
# ====================================================================
svg_2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <g>
    <!-- Balon Belakang (Komentar/Incoming) -->
    <path d="
      M 60 62
      C 60 51 69 42 80 42
      H 156
      C 167 42 176 51 176 62
      V 118
      C 176 129 167 138 156 138
      H 118
      L 90 160
      C 85 164 78 160.5 78 154
      V 138
      H 80
      C 69 138 60 129 60 118
      Z
    " fill="#FFFFFF"/>
    
    <!-- Balon Depan (Direct Message) dengan Celah Pemisah 10px ke Balon Belakang -->
    <path d="
      M 100 106
      C 100 95 109 86 120 86
      H 180
      C 191 86 200 95 200 106
      V 166
      C 200 177 191 186 180 186
      H 146
      L 122 206
      C 117 210 110 206.5 110 200
      V 186
      H 120
      C 109 186 100 177 100 166
      Z
    " fill="#FFFFFF" stroke="#111111" stroke-width="12" stroke-linejoin="round"/>
  </g>
</svg>'''

# ====================================================================
# KONSEP 3: THE ORIGAMI DISPATCH DART (Pesawat Kertas / Panah Geometris Arsitektural)
# Lipatan geometris modern monokrom yang tegas, dinamis, dan tajam,
# melambangkan pengiriman pesan langsung (Direct Message) tercepat.
# ====================================================================
svg_3 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <g transform="translate(128, 128) rotate(-15) translate(-128, -128)">
    <!-- Sayap Kiri Atas -->
    <path d="M 46 64 L 210 124 L 116 142 L 86 204 L 72 152 Z" fill="#FFFFFF"/>
    <!-- Celah Pemisah 10px dan Sayap Dalam -->
    <path d="M 210 124 L 126 146 L 144 196 Z" fill="#111111"/>
    <path d="M 190 128 L 132 144 L 144 182 Z" fill="#FFFFFF"/>
  </g>
</svg>'''

# Simpan SVG
with open(f"{out_dir}/concept_1.svg", "w") as f: f.write(svg_1)
with open(f"{out_dir}/concept_2.svg", "w") as f: f.write(svg_2)
with open(f"{out_dir}/concept_3.svg", "w") as f: f.write(svg_3)

print("SVG files generated successfully!")
