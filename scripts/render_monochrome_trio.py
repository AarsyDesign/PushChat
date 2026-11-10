import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/monochrome_fresh'

# Format Konsep:
# Kita buat 3 konsep simbol baru murni, Flat 2D monokrom, squircle #111111, solid #FFFFFF:

# Konsep A: THE DISPATCH PULSE (Balon percakapan tunggal dengan cutout petir/kilat bertenaga yang membelah secara presisi)
svg_a = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <path fill-rule="evenodd" clip-rule="evenodd" d="
    M 56 68
    C 56 52.5 68.5 40 84 40
    H 172
    C 187.5 40 200 52.5 200 68
    V 152
    C 200 167.5 187.5 180 172 180
    H 104
    L 66 212
    C 59 217 50 212 50 203
    V 175
    C 53 172 56 165 56 156
    Z
    M 134 62
    L 96 114
    H 124
    L 116 156
    L 160 102
    H 130
    L 138 62
    Z
  " fill="#FFFFFF"/>
</svg>'''

# Konsep B: THE DIALOGUE OVERLAP (Dua balon percakapan bertumpuk elegan dengan celah garis 10px rapi)
svg_b = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <g>
    <!-- Balon Belakang -->
    <path d="
      M 60 64
      C 60 51 71 40 84 40
      H 156
      C 169 40 180 51 180 64
      V 118
      C 180 131 169 142 156 142
      H 116
      L 86 166
      C 80 171 72 166.5 72 159
      V 142
      H 84
      C 71 142 60 131 60 118
      Z
    " fill="#FFFFFF"/>
    
    <!-- Balon Depan (dengan stroke pemisah 12px hitam agar celah 100% presisi) -->
    <path d="
      M 104 104
      C 104 91 115 80 128 80
      H 176
      C 189 80 200 91 200 104
      V 158
      C 200 171 189 182 176 182
      H 142
      L 118 202
      C 112 207 104 202.5 104 195
      V 182
      Z
    " fill="#FFFFFF" stroke="#111111" stroke-width="12" stroke-linejoin="round"/>
  </g>
</svg>'''

# Konsep C: THE PAPER PLANE DISPATCH (Pesawat kertas geometris origami murni, minimalis dan tajam)
svg_c = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <g transform="translate(18, 12)">
    <!-- Sayap Utama -->
    <path d="M 44 116 L 194 48 L 126 198 L 96 142 Z" fill="#FFFFFF"/>
    <!-- Bayangan/Lipatan Dalam dengan Garis Celah Hitam 10px -->
    <path d="M 194 48 L 96 142 L 138 142 Z" fill="#FFFFFF" stroke="#111111" stroke-width="10" stroke-linejoin="round"/>
  </g>
</svg>'''

with open(f"{out_dir}/concept_a.svg", "w") as f: f.write(svg_a)
with open(f"{out_dir}/concept_b.svg", "w") as f: f.write(svg_b)
with open(f"{out_dir}/concept_c.svg", "w") as f: f.write(svg_c)

cairosvg.svg2png(bytestring=svg_a.encode('utf-8'), write_to=f"{out_dir}/concept_a.png", output_width=512, output_height=512)
cairosvg.svg2png(bytestring=svg_b.encode('utf-8'), write_to=f"{out_dir}/concept_b.png", output_width=512, output_height=512)
cairosvg.svg2png(bytestring=svg_c.encode('utf-8'), write_to=f"{out_dir}/concept_c.png", output_width=512, output_height=512)

print("Icons created!")
