import cairosvg
import os

brand_dir = '/opt/data/work/pushchat/static/brand/distinct'
os.makedirs(brand_dir, exist_ok=True)

# ==============================================================================
# KONSEP 1: "The Negative Space P & D" (Minimalist Swiss / Pentagram Style)
# Bentuk: Monogram geometris murni. Balon chat luar membentuk siluet 'P', 
# rongga negatif di dalamnya membentuk siluet 'D'. 
# Karakter: Sangat solid, berwibawa, clean, tanpa petir klise.
# Palet: Deep Ink Obsidian + Electric Cobalt Blue (#2563EB & #60A5FA).
# ==============================================================================
svg_c1 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="c1_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#020617"/>
    </radialGradient>
    <linearGradient id="c1_blue" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="50%" stop-color="#2563EB"/>
      <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
  </defs>

  <rect width="512" height="512" rx="120" fill="url(#c1_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="118" fill="none" stroke="#334155" stroke-width="2"/>

  <!-- Geometric P-Chat Mark -->
  <g transform="translate(10, 0)">
    <!-- Outer Bubble Body forming letter P -->
    <path d="M 140 120
             L 280 120
             C 365 120, 420 170, 420 250
             C 420 330, 365 380, 280 380
             L 220 380
             L 160 415
             C 148 422, 140 414, 140 400
             L 140 120 Z"
          fill="url(#c1_blue)"/>

    <!-- Inner Negative Space forming letter D and dialogue window -->
    <path d="M 210 185
             L 270 185
             C 315 185, 345 210, 345 250
             C 345 290, 315 315, 270 315
             L 210 315 Z"
          fill="#020617"/>

    <!-- Subtle accent dot: The Notification Pip -->
    <circle cx="270" cy="250" r="18" fill="#38BDF8"/>
  </g>
</svg>'''

# ==============================================================================
# KONSEP 2: "The Push Jet / Paper Plane Bubble" (Action-Driven / Telegram meets Linear)
# Bentuk: Gelembung chat bundar presisi di mana ekor dan interiornya adalah
# pesawat kertas / panah luncur (Push) yang melesat keluar menembus batas bubble.
# Makna: Langsung mengirimkan DM otomatis begitu ada komentar.
# Palet: Charcoal Black + High-Contrast Electric Lime (#10B981 & #A3E635).
# ==============================================================================
svg_c2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="c2_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#18181B"/>
      <stop offset="100%" stop-color="#09090B"/>
    </radialGradient>
    <linearGradient id="c2_lime" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#A3E635"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
    <linearGradient id="c2_paper" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#E4E4E7"/>
    </linearGradient>
  </defs>

  <rect width="512" height="512" rx="120" fill="url(#c2_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="118" fill="none" stroke="#27272A" stroke-width="2"/>

  <!-- Chat Frame Line (Bold Minimalist Vector Outline) -->
  <g transform="translate(0, 0)">
    <!-- Chat Bubble Shell with open gap for the launch -->
    <path d="M 330 135
             C 210 100, 110 160, 110 260
             C 110 320, 145 370, 205 395
             L 180 435
             C 174 445, 185 452, 194 445
             L 260 400
             C 365 400, 420 330, 420 260
             C 420 220, 400 180, 360 155"
          fill="none"
          stroke="url(#c2_lime)"
          stroke-width="32"
          stroke-linecap="round"
          stroke-linejoin="round"/>

    <!-- Paper Jet / Push Dart launching out of the bubble -->
    <!-- Represents the DM being sent instantly -->
    <polygon points="410,120 190,225 285,270" fill="url(#c2_paper)"/>
    <polygon points="410,120 285,270 335,335" fill="#D4D4D8"/>
    <polygon points="410,120 285,270 285,355" fill="#A1A1AA"/>
  </g>
</svg>'''

# ==============================================================================
# KONSEP 3: "The Additive Dialogue (Bauhaus Venn)" (Modernist Dual Interaction)
# Bentuk: Dua lingkaran chat geometris murni (Komentar Publik & DM Privat)
# yang saling bertumpuk transparan. Irisan tengahnya menyala menghasilkan warna ketiga.
# Karakter: Sangat artistik, intelektual, rapi, tanpa dekorasi berlebihan.
# Palet: Deep Navy + Cyan (#06B6D4) & Sunset Orange (#F97316), irisan = White Glow.
# ==============================================================================
svg_c3 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="c3_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#020617"/>
    </radialGradient>
    <linearGradient id="c3_cyan" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#06B6D4"/>
    </linearGradient>
    <linearGradient id="c3_amber" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FB923C"/>
      <stop offset="100%" stop-color="#F43F5E"/>
    </linearGradient>
  </defs>

  <rect width="512" height="512" rx="120" fill="url(#c3_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="118" fill="none" stroke="#1E293B" stroke-width="2"/>

  <!-- Left Bubble: Comment (Cyan) with tail pointing bottom-left -->
  <g>
    <path d="M 210 150
             A 105 105 0 0 0 105 255
             C 105 285, 120 315, 140 335
             L 115 375
             C 110 383, 120 390, 128 385
             L 175 352
             A 105 105 0 0 0 210 360
             A 105 105 0 0 0 315 255
             A 105 105 0 0 0 210 150 Z"
          fill="url(#c3_cyan)"
          opacity="0.88"/>

    <!-- Right Bubble: Private DM (Coral) with tail pointing bottom-right -->
    <path d="M 302 150
             A 105 105 0 0 1 407 255
             C 407 285, 392 315, 372 335
             L 397 375
             C 402 383, 392 390, 384 385
             L 337 352
             A 105 105 0 0 1 302 360
             A 105 105 0 0 1 197 255
             A 105 105 0 0 1 302 150 Z"
          fill="url(#c3_amber)"
          style="mix-blend-mode: screen;"
          opacity="0.88"/>

    <!-- Center Bridge: Two minimalist connection pills (The Smart Link) -->
    <rect x="236" y="235" width="40" height="12" rx="6" fill="#FFFFFF"/>
    <rect x="246" y="263" width="20" height="12" rx="6" fill="#FFFFFF"/>
  </g>
</svg>'''

# ==============================================================================
# KONSEP 4: "The Bold Editorial 'DM' Monogram" (Luxury Typographic Stamp)
# Bentuk: Huruf 'D' dan 'M' yang dianyam menyatu. Lengkungan huruf 'D' memiliki ekor chat,
# dan kaki huruf 'M' menjadi pilar kokoh. 
# Karakter: Seperti brand fintech/fashion mewah (ala Apple, Vercel, Linear).
# Palet: Monokromatik Ultra-Clean (Pure White typography di atas Titanium Dark Slate).
# ==============================================================================
svg_c4 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="c4_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#1E2330"/>
      <stop offset="100%" stop-color="#0A0C10"/>
    </radialGradient>
    <linearGradient id="c4_silver" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="60%" stop-color="#F1F5F9"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
    <linearGradient id="c4_accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#8B5CF6"/>
    </linearGradient>
  </defs>

  <rect width="512" height="512" rx="120" fill="url(#c4_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="118" fill="none" stroke="#334155" stroke-width="2"/>

  <g transform="translate(15, 0)">
    <!-- Backbone of 'D' (Left Bar with rounded ends) -->
    <rect x="110" y="130" width="48" height="252" rx="24" fill="url(#c4_silver)"/>

    <!-- Curve of 'D' featuring a sharp, classy chat tail at bottom -->
    <path d="M 158 130
             L 240 130
             C 325 130, 395 185, 395 256
             C 395 320, 340 370, 265 380
             L 295 415
             C 299 420, 292 426, 286 421
             L 230 382
             L 158 382 Z"
          fill="url(#c4_silver)"/>

    <!-- Inner Hollow of 'D' -->
    <path d="M 158 178
             L 235 178
             C 285 178, 335 210, 335 256
             C 335 302, 285 334, 235 334
             L 158 334 Z"
          fill="#0A0C10"/>

    <!-- Elegant Forward Slash / Automation Chevron in Electric Iris -->
    <path d="M 235 210 L 285 256 L 235 302"
          fill="none"
          stroke="url(#c4_accent)"
          stroke-width="20"
          stroke-linecap="round"
          stroke-linejoin="round"/>
  </g>
</svg>'''

distinct_list = [
    ('concept-1-swiss-p-bubble', svg_c1),
    ('concept-2-paper-plane-jet', svg_c2),
    ('concept-3-additive-venn', svg_c3),
    ('concept-4-editorial-dm-monogram', svg_c4)
]

for name, svg in distinct_list:
    svg_path = f'{brand_dir}/{name}.svg'
    png_path = f'{brand_dir}/{name}.png'
    with open(svg_path, 'w') as f:
        f.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=png_path, output_width=1024, output_height=1024)

# Bikin Lembar Perbandingan Baru yang Benar-Benar Berbeda
showcase_distinct_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1600" width="1600" height="1600">
  <defs>
    <radialGradient id="sc_bg" cx="50%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#0F131D"/>
      <stop offset="100%" stop-color="#040608"/>
    </radialGradient>
  </defs>

  <rect width="1600" height="1600" fill="url(#sc_bg)"/>

  <!-- Main Header -->
  <text x="800" y="100" font-family="'Inter', -apple-system, sans-serif" font-size="40" font-weight="800" fill="#FFFFFF" text-anchor="middle" letter-spacing="-1">PUSHDM — 4 DISTINCT BRAND ARCHETYPES</text>
  <text x="800" y="145" font-family="'Inter', -apple-system, sans-serif" font-size="18" font-weight="500" fill="#94A3B8" text-anchor="middle" letter-spacing="3">DIFFERENT SHAPES • DIFFERENT METAPHORS • DIFFERENT COLOR SYSTEMS</text>

  <!-- GRID 1: Top Left - Concept 1 -->
  <g transform="translate(180, 200)">
    <g transform="scale(0.85)">{svg_c1[svg_c1.find('<rect width="512"'):svg_c1.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">1. THE NEGATIVE SPACE 'P &amp; D'</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#60A5FA" text-anchor="middle">Minimalist Swiss • Monogram • Cobalt Blue</text>
  </g>

  <!-- GRID 2: Top Right - Concept 2 -->
  <g transform="translate(900, 200)">
    <g transform="scale(0.85)">{svg_c2[svg_c2.find('<rect width="512"'):svg_c2.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">2. THE PAPER JET / PUSH DART</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#A3E635" text-anchor="middle">Action / Send Metaphor • Neon Lime &amp; White</text>
  </g>

  <!-- GRID 3: Bottom Left - Concept 3 -->
  <g transform="translate(180, 870)">
    <g transform="scale(0.85)">{svg_c3[svg_c3.find('<rect width="512"'):svg_c3.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">3. THE ADDITIVE DIALOGUE</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#FB923C" text-anchor="middle">Bauhaus Venn • Comment + DM • Cyan &amp; Sunset</text>
  </g>

  <!-- GRID 4: Bottom Right - Concept 4 -->
  <g transform="translate(900, 870)">
    <g transform="scale(0.85)">{svg_c4[svg_c4.find('<rect width="512"'):svg_c4.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">4. THE EDITORIAL DM MONOGRAM</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#CBD5E1" text-anchor="middle">Luxury Typographic • Titanium Silver &amp; Iris</text>
  </g>
</svg>'''

distinct_showcase_path = f'{brand_dir}/pushdm-showcase-truly-distinct.png'
cairosvg.svg2png(bytestring=showcase_distinct_svg.encode(), write_to=distinct_showcase_path, output_width=1600, output_height=1600)

print('Distinct archetypes generated successfully!')
