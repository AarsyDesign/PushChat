import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/pure_clarity'
os.makedirs(out_dir, exist_ok=True)

# Patokan Resmi PushNotif:
# <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
# <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
# <rect x="172" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>

# Di PushNotif: Badge persegi di pojok kanan atas = "NOTIF"
# Di PushDM: Badge di pojok kanan atas diubah menjadi "CHAT BUBBLE" = "DM"
# Tapi harus dibuat dengan geometri kurva yang SANGAT BERSIH, RAPI, dan PRESISI!

# Chat Badge Vektor Bersih:
# Lingkaran / rounded squircle di pojok kanan atas (x=168..212, y=40..84)
# Dengan ekor segitiga rounded yang mengarah ke huruf P (ke arah kiri bawah)
# Dipotong dengan gap stroke="#111111" stroke-width="10" yang sempurna!

chat_badge_path = (
    "M 172 44 "
    "H 206 "
    "C 214 44 220 50 220 58 "
    "V 70 "
    "C 220 78 214 84 206 84 "
    "H 188 "
    "L 174 95 "
    "C 171 97 167 95 167 91 "
    "V 84 "
    "C 161 84 156 78 156 70 "
    "V 58 "
    "C 156 50 161 44 172 44 Z"
)

# 1. PUSHDM OFFICIAL MARK (Vector Master)
svg_pushdm = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <!-- Container 100% sama dengan PushNotif -->
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Huruf P 100% SAMA PERSIS dengan PushNotif -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
  <!-- Chat Bubble Badge (Menggantikan Kotak Notif) dengan Stroke Gap 10px persis -->
  <path d="M 174 44 C 164 44 156 52 156 62 C 156 68 159 73 164 76 V 88 L 176 80 H 202 C 212 80 220 72 220 62 C 220 52 212 44 202 44 Z" 
        fill="#FFFFFF" 
        stroke="#111111" 
        stroke-width="10" 
        stroke-linejoin="round"/>
</svg>'''

# 2. Alternatif Badge: Speech bubble murni yang sangat bersih (Circle + Tail)
svg_pushdm_circle_bubble = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
  <!-- Circular Bubble Badge dengan ekor kecil ke bawah kiri -->
  <path d="M 188 42 C 174.7 42 164 52.7 164 66 C 164 71.5 165.8 76.5 169 80.5 L 165 91 C 164.5 92.5 166 93.8 167.3 93.1 L 178 87.5 C 181.1 89.1 184.4 90 188 90 C 201.3 90 212 79.3 212 66 C 212 52.7 201.3 42 188 42 Z" 
        fill="#FFFFFF" 
        stroke="#111111" 
        stroke-width="10" 
        stroke-linejoin="round"/>
</svg>'''

# 3. Lembar Presentasi 1 Gambar Bersih & Rapi
with open('/opt/data/work/pushnotif/static/brand/logo-mark.svg') as f:
    pushnotif_svg = f.read()

showcase_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 480" width="900" height="480" fill="#0A0B0E">
  <rect width="900" height="480" fill="#0A0B0E"/>

  <!-- Header -->
  <text x="50" y="50" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">Sister Brand: PushNotif &amp; PushDM</text>
  <text x="50" y="75" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="400" fill="#71717A">100% geometri murni, sudut kurva presisi, konsisten tanpa ornamen rusak.</text>

  <!-- Kolom 1: PushNotif (Kakak / Benchmark) -->
  <g transform="translate(60, 110)">
    <rect width="230" height="320" rx="16" fill="#121318" stroke="#1F2028" stroke-width="1"/>
    <g transform="translate(45, 30) scale(0.55)">
      {pushnotif_svg}
    </g>
    <text x="115" y="215" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">PushNotif</text>
    <text x="115" y="238" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12" font-weight="500" fill="#71717A">P + Notification Badge</text>
    <rect x="65" y="260" width="100" height="24" rx="12" fill="#182820"/>
    <text x="115" y="276" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="600" fill="#34D399">Benchmark</text>
  </g>

  <!-- Kolom 2: PushDM Opsi 1 (Rounded Bubble) -->
  <g transform="translate(335, 110)">
    <rect width="230" height="320" rx="16" fill="#121318" stroke="#3B82F6" stroke-width="1.5"/>
    <g transform="translate(45, 30) scale(0.55)">
      {svg_pushdm}
    </g>
    <text x="115" y="215" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">PushDM (Opsi 1)</text>
    <text x="115" y="238" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12" font-weight="500" fill="#3B82F6">P + Rounded Chat Badge</text>
    <text x="115" y="275" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">Badge persegi PushNotif</text>
    <text x="115" y="292" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">menjadi balon chat rounded.</text>
  </g>

  <!-- Kolom 3: PushDM Opsi 2 (Circle Bubble) -->
  <g transform="translate(610, 110)">
    <rect width="230" height="320" rx="16" fill="#121318" stroke="#1F2028" stroke-width="1"/>
    <g transform="translate(45, 30) scale(0.55)">
      {svg_pushdm_circle_bubble}
    </g>
    <text x="115" y="215" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">PushDM (Opsi 2)</text>
    <text x="115" y="238" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12" font-weight="500" fill="#A1A1AA">P + Circle Chat Badge</text>
    <text x="115" y="275" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">Badge PushNotif</text>
    <text x="115" y="292" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">menjadi balon chat bulat.</text>
  </g>
</svg>'''

cairosvg.svg2png(bytestring=svg_pushdm.encode(), write_to=f'{out_dir}/pushdm-clean-1.png', output_width=512, output_height=512)
cairosvg.svg2png(bytestring=svg_pushdm_circle_bubble.encode(), write_to=f'{out_dir}/pushdm-clean-2.png', output_width=512, output_height=512)
cairosvg.svg2png(bytestring=showcase_svg.encode(), write_to=f'{out_dir}/showcase-clean.png', output_width=1800, output_height=960)

with open(f'{out_dir}/pushdm-clean-1.svg', 'w') as f:
    f.write(svg_pushdm)

print("Generated clean, precise SVG and showcase!")