import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/fresh_v4'
os.makedirs(out_dir, exist_ok=True)

# Parameter Utama Sister Brand PushNotif:
# ViewBox: 0 0 256 256
# Frame: rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"
# Glyph Fill: #FFFFFF
# Stroke cutout: stroke="#111111" stroke-width="10"

# ==============================================================================
# Model 1: "The Pure Speech Bubble + Floating Spark Badge"
# Balon chat tunggal yang sangat proporsional & tebal (chubby / rounded),
# dengan aksen badge mengambang khas PushNotif di kanan atas (10px cut border).
# ==============================================================================
m1_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>

  <!-- Main Chat Bubble Body (Solid White, Thick & Friendly) -->
  <path d="M 60 84
           C 60 66, 76 54, 98 54
           H 158
           C 180 54, 196 66, 196 84
           V 130
           C 196 148, 180 160, 158 160
           H 106
           L 72 186
           C 66 190, 60 186, 60 178
           V 160
           C 60 160, 60 156, 60 148
           Z"
        fill="#FFFFFF"/>

  <!-- Inner Pill Cutout (Message Window) -->
  <rect x="88" y="94" width="80" height="26" rx="13" fill="#111111"/>

  <!-- Floating Badge Kanan Atas (Sister Brand DNA PushNotif: rx 14, stroke 10px #111111) -->
  <rect x="172" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

# ==============================================================================
# Model 2: "The Overlapping Bubbles (Komentar & DM)"
# Dua balon chat berdampingan / tumpuk dengan cutout stroke tebal 10px.
# Balon kiri (Komentar) punya cutout elipsis, balon kanan (DM) lebih depan.
# ==============================================================================
m2_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>

  <!-- Back Bubble: Komentar Masuk (Kiri Atas) -->
  <path d="M 54 80
           C 54 65, 66 54, 82 54
           H 142
           C 158 54, 170 65, 170 80
           V 112
           C 170 127, 158 138, 142 138
           H 116
           L 90 156
           C 85 159, 80 156, 80 150
           V 138
           H 82
           C 66 138, 54 127, 54 112
           Z"
        fill="#FFFFFF"/>

  <!-- 3 Dots cutout di bubble kiri -->
  <circle cx="86" cy="96" r="6" fill="#111111"/>
  <circle cx="112" cy="96" r="6" fill="#111111"/>
  <circle cx="138" cy="96" r="6" fill="#111111"/>

  <!-- Front Bubble: DM Keluar (Kanan Bawah) dengan Cutout Border 10px #111111 -->
  <path d="M 104 118
           C 104 105, 115 96, 128 96
           H 178
           C 191 96, 202 105, 202 118
           V 152
           C 202 165, 191 174, 178 174
           H 166
           V 194
           C 166 199, 160 202, 156 198
           L 136 174
           H 128
           C 115 174, 104 165, 104 152
           Z"
        fill="#FFFFFF"
        stroke="#111111"
        stroke-width="10"
        stroke-linejoin="round"/>
</svg>'''

# ==============================================================================
# Model 3: "The P-Chat Hybrid (Push DNA Murni)"
# Batang huruf P vertikal kokoh + loop kepala berbentuk balon chat dengan ekor manis
# + Floating badge kotak di kanan atas.
# ==============================================================================
m3_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>

  <!-- Stem P + Loop Chat Bubble yang menyatu -->
  <path fill-rule="evenodd" clip-rule="evenodd"
        d="M 64 76
           C 64 64.95, 72.95 56, 84 56
           H 146
           C 170.3 56, 190 75.7, 190 100
           C 190 124.3, 170.3 144, 146 144
           H 122
           L 104 160
           C 100 163.5, 96 161, 96 156
           V 144
           L 104 144
           V 188
           C 104 199.05, 95.05 208, 84 208
           C 72.95 208, 64 199.05, 64 188
           V 76 Z
           M 104 92
           V 122
           H 140
           C 146.6 122, 152 116.6, 152 110
           V 104
           C 152 97.4, 146.6 92, 140 92
           H 104 Z"
        fill="#FFFFFF"/>

  <!-- Floating Badge Kanan Atas -->
  <rect x="172" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

# Simpan SVG satuan & PNG
for name, svg in [('model-1-bubble-badge', m1_svg), ('model-2-comment-to-dm', m2_svg), ('model-3-p-chat-hybrid', m3_svg)]:
    with open(f'{out_dir}/{name}.svg', 'w') as f:
        f.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f'{out_dir}/{name}.png', output_width=512, output_height=512)

# Buat Lembar Komparasi 3 Opsi Berdampingan + Referensi PushNotif Asli
with open('/opt/data/work/pushnotif/static/brand/logo-mark.svg') as f:
    pn_ref = f.read()

showcase = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 680" width="1200" height="680" fill="#0E0F14">
  <rect width="1200" height="680" fill="#0E0F14"/>

  <!-- Header -->
  <text x="60" y="65" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="26" font-weight="800" fill="#FFFFFF">PushDM — Eksplorasi Sister Brand (Basis Desain PushNotif)</text>
  <text x="60" y="98" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="14" font-weight="500" fill="#71717A">Squircle #111111, Solid White #FFFFFF, Flat 2D, Garis Celah 10px.</text>

  <!-- Referensi Asli PushNotif -->
  <g transform="translate(930, 32)">
    <rect width="210" height="76" rx="14" fill="#181920" stroke="#272730" stroke-width="1"/>
    <g transform="translate(14, 11) scale(0.21)">
      {pn_ref}
    </g>
    <text x="76" y="34" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="700" fill="#FFFFFF">PushNotif</text>
    <text x="76" y="52" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="500" fill="#71717A">Referensi Kakak</text>
  </g>

  <line x1="60" y1="130" x2="1140" y2="130" stroke="#22232C" stroke-width="1"/>

  <!-- Kolom 1 -->
  <g transform="translate(60, 160)">
    <rect width="340" height="460" rx="20" fill="#14151D" stroke="#22232C" stroke-width="1"/>
    <g transform="translate(42, 35) scale(1)">
      {m1_svg}
    </g>
    <text x="35" y="335" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="18" font-weight="800" fill="#FFFFFF">Opsi 1: Pure Chat + Badge</text>
    <text x="35" y="365" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="500" fill="#A1A1AA">Balon chat tebal &amp; bersahabat.</text>
    <text x="35" y="390" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="500" fill="#A1A1AA">Ada rongga pesan horizontal,</text>
    <text x="35" y="415" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="700" fill="#3B82F6">dengan badge khas PushNotif di atas.</text>
  </g>

  <!-- Kolom 2 -->
  <g transform="translate(430, 160)">
    <rect width="340" height="460" rx="20" fill="#14151D" stroke="#22232C" stroke-width="1"/>
    <g transform="translate(42, 35) scale(1)">
      {m2_svg}
    </g>
    <text x="35" y="335" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="18" font-weight="800" fill="#FFFFFF">Opsi 2: Comment to DM</text>
    <text x="35" y="365" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="500" fill="#A1A1AA">Dua balon percakapan bertumpuk.</text>
    <text x="35" y="390" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="500" fill="#A1A1AA">Balon belakang = Komentar audiens,</text>
    <text x="35" y="415" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="700" fill="#10B981">Balon depan = DM balasan otomatis.</text>
  </g>

  <!-- Kolom 3 -->
  <g transform="translate(800, 160)">
    <rect width="340" height="460" rx="20" fill="#14151D" stroke="#22232C" stroke-width="1"/>
    <g transform="translate(42, 35) scale(1)">
      {m3_svg}
    </g>
    <text x="35" y="335" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="18" font-weight="800" fill="#FFFFFF">Opsi 3: The P-Chat Hybrid</text>
    <text x="35" y="365" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="500" fill="#A1A1AA">Paling identik dengan PushNotif.</text>
    <text x="35" y="390" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="500" fill="#A1A1AA">Batang huruf P kokoh, loop kepala</text>
    <text x="35" y="415" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="700" fill="#8B5CF6">berbentuk balon chat dengan ekor manis.</text>
  </g>
</svg>'''

cairosvg.svg2png(bytestring=showcase.encode(), write_to=f'{out_dir}/showcase-3-options.png', output_width=1200, output_height=680)
print('Done!')
