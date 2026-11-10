import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/pushnotif_family'
os.makedirs(out_dir, exist_ok=True)

# ==============================================================================
# PUSHNOTIF DESIGN SYSTEM (SISTER BRAND ARCHITECTURE):
# Canvas: 256x256
# Outer Tile: <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
# Glyph Fill: #FFFFFF
# Gap Stroke: #111111, stroke-width="10"
# Style: Ultra-bold, flat 2D, Swiss/Neo-grotesque geometry, no gradients, no 3D
# ==============================================================================

# VARIATION 1: The Direct Sister (P + Floating Speech Bubble Badge)
# Huruf 'P' kokoh ala PushNotif, dengan badge di kanan atas berbentuk Speech Bubble bersudut manis
v1_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <!-- Outer Squircle Tile -->
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>

  <!-- Stem and Loop of 'P' (Identical Push DNA) -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>

  <!-- Sister Accent: Floating Chat Bubble Badge with Tail instead of plain dot -->
  <!-- Tail points down-left toward the P letter -->
  <path d="M 166 42 
           H 204 
           C 212 42, 218 48, 218 56 
           V 74 
           C 218 82, 212 88, 204 88 
           H 184 
           L 172 98 
           C 168 101, 164 98, 164 94 
           V 88 
           C 158 88, 154 82, 154 74 
           V 56 
           C 154 48, 158 42, 166 42 Z" 
        fill="#FFFFFF" 
        stroke="#111111" 
        stroke-width="8" 
        stroke-linejoin="round"/>
</svg>'''

# VARIATION 2: The Integrated Chat-P (Monogram P yang loop kepalanya adalah speech bubble ber-ekor)
v2_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <!-- Outer Squircle Tile -->
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>

  <!-- P Body where the counter is a clean message window and the loop has an elegant chat pointer -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M 64 74 C 64 63.95 72.05 56 82 56 H 152 C 176.3 56 196 75.7 196 100 C 196 124.3 176.3 144 152 144 H 132 L 110 162 C 106 165 102 163 102 158 V 144 H 102 V 188 C 102 197.95 93.95 206 84 206 C 74.05 206 66 197.95 66 188 L 64 74 Z M 102 88 V 120 H 146 C 152.6 120 158 114.6 158 108 C 158 101.4 152.6 96 146 96 L 146 88 H 102 Z" fill="#FFFFFF"/>

  <!-- Floating DM Spark / Square Accent in the top right -->
  <rect x="174" y="44" width="36" height="36" rx="13" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

# VARIATION 3: The Pure Double Bubble (Dua balon chat monokrom tebal bertumpuk ala PushNotif)
v3_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <!-- Outer Squircle Tile -->
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>

  <!-- Back Bubble (Public Comment) - Outlined geometry with 10px cut -->
  <path d="M 62 82 C 62 68 74 58 88 58 H 168 C 182 58 194 68 194 82 V 118 C 194 132 182 142 168 142 H 144 L 126 156 C 122 159 116 156 116 151 V 142 H 88 C 74 142 62 132 62 118 Z" 
        fill="#FFFFFF"/>

  <!-- Cutout window inside back bubble -->
  <rect x="90" y="84" width="76" height="28" rx="14" fill="#111111"/>

  <!-- Front Bubble (Automated DM) with crisp #111111 gap stroke -->
  <path d="M 88 126 C 88 114 98 104 110 104 H 176 C 188 104 198 114 198 126 V 158 C 198 170 188 180 176 180 H 162 V 194 C 162 199 156 202 152 199 L 134 180 H 110 C 98 180 88 170 88 158 Z" 
        fill="#FFFFFF" 
        stroke="#111111" 
        stroke-width="10" 
        stroke-linejoin="round"/>
</svg>'''

# VARIATION 4: The PushDM Monogram Lockup (Huruf 'P' & 'D' berwujud balon percakapan monolitik)
v4_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <!-- Outer Squircle Tile -->
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>

  <!-- Left Stem 'P' -->
  <rect x="58" y="56" width="38" height="144" rx="19" fill="#FFFFFF"/>

  <!-- Main Speech Bubble forming the Loop of 'P' and body of 'D' -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M 94 56 H 152 C 178 56 198 76 198 102 C 198 128 178 148 152 148 H 122 L 102 166 C 98 169 94 167 94 162 V 56 Z M 122 86 H 146 C 156 86 164 93 164 102 C 164 111 156 118 146 118 H 122 V 86 Z" fill="#FFFFFF"/>

  <!-- Sister Accent: Floating DM indicator in top right -->
  <rect x="174" y="44" width="36" height="36" rx="13" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

# Write individual SVGs
for idx, (svg, name) in enumerate([(v1_svg, 'option1-sister-chat-badge'), 
                                   (v2_svg, 'option2-integrated-chat-p'), 
                                   (v3_svg, 'option3-double-bubble-dialogue'), 
                                   (v4_svg, 'option4-bold-dm-monogram')], 1):
    with open(f'{out_dir}/{name}.svg', 'w') as f:
        f.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f'{out_dir}/{name}.png', output_width=512, output_height=512)

# ==============================================================================
# Generate a unified 4-Grid Showcase with PushNotif Original Reference on top!
# ==============================================================================
# Read original pushnotif svg
with open('/opt/data/work/pushnotif/static/brand/logo-mark.svg') as f:
    pn_svg_inner = f.read()

showcase_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" width="1200" height="900" fill="#0C0D12">
  <rect width="1200" height="900" fill="#0C0D12"/>

  <!-- Header -->
  <text x="60" y="70" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="28" font-weight="800" fill="#FFFFFF" letter-spacing="-0.5">PushDM Brand Identity Exploration</text>
  <text x="60" y="105" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="15" font-weight="500" fill="#71717A">Desain 1 keluarga resmi bersama PushNotif: Flat 2D, Monokrom Solid (#111111 &amp; #FFFFFF), Squircle Frame.</text>

  <!-- Reference Box: Original PushNotif -->
  <g transform="translate(900, 35)">
    <rect width="240" height="85" rx="16" fill="#18181B" stroke="#27272A" stroke-width="1.5"/>
    <g transform="translate(16, 14) scale(0.24)">
      {pn_svg_inner}
    </g>
    <text x="86" y="38" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">PushNotif</text>
    <text x="86" y="58" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="500" fill="#A1A1AA">Referensi Asli (Kakak)</text>
  </g>

  <!-- Hairline Divider -->
  <line x1="60" y1="140" x2="1140" y2="140" stroke="#27272A" stroke-width="1"/>

  <!-- GRID 2x2 -->
  <!-- Option 1 -->
  <g transform="translate(60, 180)">
    <rect width="520" height="320" rx="20" fill="#13141A" stroke="#27272A" stroke-width="1.5"/>
    <g transform="translate(35, 35) scale(0.98)">
      {v1_svg}
    </g>
    <text x="310" y="80" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="20" font-weight="800" fill="#FFFFFF">Konsep 1: Sister Chat Badge</text>
    <text x="310" y="112" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#3B82F6">DNA 100% Identik PushNotif</text>
    <text x="310" y="145" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">Huruf 'P' display tebal yang sama persis.</text>
    <text x="310" y="170" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">Bedanya: titik notifikasi diganti menjadi</text>
    <text x="310" y="195" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#FFFFFF">balon obrolan DM bersudut manis.</text>
  </g>

  <!-- Option 2 -->
  <g transform="translate(620, 180)">
    <rect width="520" height="320" rx="20" fill="#13141A" stroke="#27272A" stroke-width="1.5"/>
    <g transform="translate(35, 35) scale(0.98)">
      {v2_svg}
    </g>
    <text x="310" y="80" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="20" font-weight="800" fill="#FFFFFF">Konsep 2: Integrated Chat-P</text>
    <text x="310" y="112" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#10B981">Monogram P + Ekor Chat</text>
    <text x="310" y="145" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">Kepala loop huruf 'P' dirancang melengkung</text>
    <text x="310" y="170" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">dengan ekor percakapan organik.</text>
    <text x="310" y="195" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#FFFFFF">Tetap mempertahankan badge kanan atas.</text>
  </g>

  <!-- Option 3 -->
  <g transform="translate(60, 530)">
    <rect width="520" height="320" rx="20" fill="#13141A" stroke="#27272A" stroke-width="1.5"/>
    <g transform="translate(35, 35) scale(0.98)">
      {v3_svg}
    </g>
    <text x="310" y="80" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="20" font-weight="800" fill="#FFFFFF">Konsep 3: Dual Dialogue</text>
    <text x="310" y="112" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#F59E0B">Komentar Publik -> DM Privat</text>
    <text x="310" y="145" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">Dua balon chat monokrom tebal bertumpuk.</text>
    <text x="310" y="170" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">Garis batas potongan hitam 10px persis</text>
    <text x="310" y="195" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#FFFFFF">seperti potongan badge PushNotif.</text>
  </g>

  <!-- Option 4 -->
  <g transform="translate(620, 530)">
    <rect width="520" height="320" rx="20" fill="#13141A" stroke="#27272A" stroke-width="1.5"/>
    <g transform="translate(35, 35) scale(0.98)">
      {v4_svg}
    </g>
    <text x="310" y="80" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="20" font-weight="800" fill="#FFFFFF">Konsep 4: Bold P-DM Monogram</text>
    <text x="310" y="112" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#8B5CF6">Kombinasi Stem &amp; Balon Chat</text>
    <text x="310" y="145" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">Tiang kapsul vertikal terpisah di kiri,</text>
    <text x="310" y="170" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="400" fill="#A1A1AA">dengan balon chat huruf 'D' di kanan</text>
    <text x="310" y="195" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600" fill="#FFFFFF">dan floating badge khas di atasnya.</text>
  </g>
</svg>'''

showcase_path = f'{out_dir}/pushdm-family-showcase.png'
cairosvg.svg2png(bytestring=showcase_svg.encode(), write_to=showcase_path, output_width=1200, output_height=900)
print('PushNotif family showcase generated successfully!')
