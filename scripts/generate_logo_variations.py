import cairosvg
import os

brand_dir = '/opt/data/work/pushchat/static/brand/variations'
os.makedirs(brand_dir, exist_ok=True)

# ==============================================================================
# VARIATION 1: "The Kinetic Dual-Bubble" (Evolusi Lebih Sleek dari V3)
# Dua balon chat organik gradasi ultraviolet & sunset coral, membentuk ilusi P + D
# dengan aksen kilat aerodinamis presisi tinggi.
# ==============================================================================
svg_var1 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="v1_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#141824"/>
      <stop offset="60%" stop-color="#0B0D13"/>
      <stop offset="100%" stop-color="#050608"/>
    </radialGradient>
    <linearGradient id="v1_grad_back" x1="10%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="50%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>
    <linearGradient id="v1_grad_front" x1="10%" y1="15%" x2="90%" y2="85%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="55%" stop-color="#FB7185"/>
      <stop offset="100%" stop-color="#FDA4AF"/>
    </linearGradient>
    <linearGradient id="v1_sheen" x1="25%" y1="0%" x2="75%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.4"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="v1_shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="-6" dy="12" stdDeviation="14" flood-color="#030508" flood-opacity="0.65"/>
    </filter>
  </defs>

  <rect width="512" height="512" rx="124" fill="url(#v1_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Back Bubble (Audience Engagement) -->
  <path d="M 175 130 C 270 130, 360 160, 360 245 C 360 295, 320 338, 255 348 C 220 354, 180 348, 145 330 L 105 348 C 98 351, 90 344, 93 336 L 106 302 C 96 285, 90 265, 90 245 C 90 165, 130 130, 175 130 Z"
        fill="url(#v1_grad_back)"/>
  <path d="M 175 133 C 265 133, 350 162, 353 242 C 335 172, 255 146, 170 146 C 135 146, 110 154, 96 162 C 105 144, 135 133, 175 133 Z"
        fill="url(#v1_sheen)"/>

  <!-- Front Bubble (Instant Automation) -->
  <path d="M 325 190 C 390 190, 420 232, 420 280 C 420 345, 360 385, 290 385 C 268 385, 248 379, 232 370 L 195 388 C 187 392, 178 385, 182 376 L 191 350 C 176 333, 168 310, 168 280 C 168 222, 230 190, 325 190 Z"
        fill="url(#v1_grad_front)" filter="url(#v1_shadow)"/>
  <path d="M 325 193 C 385 193, 412 232, 414 274 C 395 220, 335 202, 255 202 C 215 202, 188 209, 175 216 C 185 201, 225 193, 325 193 Z"
        fill="url(#v1_sheen)"/>

  <!-- Razor Lightning -->
  <path d="M 292 236 L 272 274 L 298 274 L 262 331 L 274 288 L 250 288 Z"
        fill="#FFFFFF" opacity="0.98"/>
</svg>'''

# ==============================================================================
# VARIATION 2: "The Monogram P-Bubble & Dynamic Lightning"
# Monogram huruf 'P' yang tebal dan berwibawa, di mana perut 'P' dibentuk
# seperti balon chat modern dengan negative-space kilat di tengahnya.
# Sangat kuat, berkarakter, dan mudah diingat di ukuran favicon terkecil sekalipun.
# ==============================================================================
svg_var2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="v2_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#141824"/>
      <stop offset="60%" stop-color="#0B0D13"/>
      <stop offset="100%" stop-color="#050608"/>
    </radialGradient>
    <linearGradient id="v2_pgrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="45%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#EC4899"/>
    </linearGradient>
    <linearGradient id="v2_tailgrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#EC4899"/>
      <stop offset="100%" stop-color="#F43F5E"/>
    </linearGradient>
    <linearGradient id="v2_sheen" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="v2_glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="20" result="blur"/>
    </filter>
  </defs>

  <rect width="512" height="512" rx="124" fill="url(#v2_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Subtle ambient glow -->
  <circle cx="256" cy="256" r="130" fill="#6366F1" opacity="0.25" filter="url(#v2_glow)"/>

  <!-- Group Monogram P-Bubble -->
  <g transform="translate(10, 0)">
    <!-- Vertical Spine of 'P' -->
    <rect x="120" y="120" width="58" height="272" rx="29" fill="url(#v2_pgrad)"/>

    <!-- Bubble Head of 'P' (Outer Chat Bubble loop) -->
    <path d="M 149 120
             L 280 120
             C 355 120, 412 165, 412 232
             C 412 290, 368 335, 305 342
             L 332 376
             C 336 382, 330 388, 323 384
             L 270 344
             L 149 344 Z"
          fill="url(#v2_pgrad)"/>

    <!-- Inner Cutout / Negative Space shaped like a Lightning Spark & Chat Eye -->
    <path d="M 178 172
             L 275 172
             C 320 172, 354 198, 354 232
             C 354 266, 320 292, 275 292
             L 178 292 Z"
          fill="#0C0E15"/>

    <!-- Sharp White Kinetic Lightning suspended in the center -->
    <path d="M 270 188
             L 242 234
             L 276 234
             L 230 296
             L 246 250
             L 216 250 Z"
          fill="#FFFFFF"/>

    <!-- Soft Sheen Highlight across top loop -->
    <path d="M 152 124
             L 278 124
             C 345 124, 400 160, 404 220
             C 382 170, 325 146, 250 146
             L 152 146 Z"
          fill="url(#v2_sheen)"/>
  </g>
</svg>'''

# ==============================================================================
# VARIATION 3: "The Origami Ribbon Loop (Infinite Flow)"
# Satu pita gradasi 3D modern yang melipat secara dinamis membentuk gelembung chat
# bersayap dengan ekor aerodinamis. Sangat artistik, luxury, dan classy (gaya Stripe/Linear).
# ==============================================================================
svg_var3 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="v3_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#141824"/>
      <stop offset="60%" stop-color="#0B0D13"/>
      <stop offset="100%" stop-color="#050608"/>
    </radialGradient>
    <linearGradient id="v3_ribbon1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4F46E5"/>
      <stop offset="50%" stop-color="#7C3AED"/>
      <stop offset="100%" stop-color="#A855F7"/>
    </linearGradient>
    <linearGradient id="v3_ribbon2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#EC4899"/>
      <stop offset="50%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#FB923C"/>
    </linearGradient>
    <linearGradient id="v3_fold" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#000000" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="v3_sheen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="v3_shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#030508" flood-opacity="0.7"/>
    </filter>
  </defs>

  <rect width="512" height="512" rx="124" fill="url(#v3_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Center Artwork: Continuous Origami Ribbon Chat Bubble -->
  <g transform="translate(10, -5)" filter="url(#v3_shadow)">
    <!-- Back Loop: Indigo to Violet ribbon flowing upwards -->
    <path d="M 180 320
             C 120 320, 95 260, 95 215
             C 95 145, 160 110, 245 110
             C 335 110, 405 155, 405 230
             C 405 295, 350 340, 275 340
             L 275 390
             C 275 400, 262 405, 255 396
             L 215 348
             C 200 344, 188 335, 180 320 Z"
          fill="url(#v3_ribbon1)"/>

    <!-- Front Folding Ribbon: Transiting from Violet to Sunset Coral across the bottom -->
    <path d="M 170 205
             C 170 160, 215 130, 270 130
             C 340 130, 395 170, 395 235
             C 395 290, 345 330, 280 330
             L 240 375
             C 234 382, 222 378, 224 368
             L 230 330
             C 195 325, 170 295, 170 250
             L 170 205 Z"
          fill="url(#v3_ribbon2)"/>

    <!-- Subtle origami shadow at the intersection -->
    <path d="M 270 130 L 270 330 L 285 330 C 350 330, 395 290, 395 235 C 395 170, 340 130, 270 130 Z"
          fill="url(#v3_fold)"/>

    <!-- Clean Sleek Spark in the Negative Core -->
    <path d="M 265 195
             L 245 230
             L 270 230
             L 235 285
             L 248 245
             L 225 245 Z"
          fill="#FFFFFF"
          opacity="0.95"/>

    <!-- Rim Light Sheen -->
    <path d="M 185 116
             C 240 114, 340 132, 385 185
             C 360 145, 290 128, 220 128
             C 180 128, 140 138, 115 155
             C 130 135, 155 120, 185 116 Z"
          fill="url(#v3_sheen)"/>
  </g>
</svg>'''

# ==============================================================================
# VARIATION 4: "The Social Radar / Resonant Pulse Bubble"
# Gelembung chat membulat dengan gelombang transmisi konsentris (Radar / Resonance),
# melambangkan viralitas komentar yang langsung terpantau dan ditangkap otomatis.
# Tampil sangat futuristik, presisi, dan berteknologi tinggi.
# ==============================================================================
svg_var4 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="v4_bg" cx="50%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#141824"/>
      <stop offset="60%" stop-color="#0B0D13"/>
      <stop offset="100%" stop-color="#050608"/>
    </radialGradient>
    <linearGradient id="v4_bubble" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6366F1"/>
      <stop offset="50%" stop-color="#8B5CF6"/>
      <stop offset="100%" stop-color="#D946EF"/>
    </linearGradient>
    <linearGradient id="v4_sheen" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="v4_glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="16" result="blur"/>
    </filter>
  </defs>

  <rect width="512" height="512" rx="124" fill="url(#v4_bg)"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Radar / Kinetic Signal Arcs emitting from top right -->
  <g transform="translate(10, 5)">
    <!-- Outer Arc -->
    <path d="M 330 110 C 375 125, 410 160, 425 205"
          fill="none" stroke="#EC4899" stroke-width="6" stroke-linecap="round" opacity="0.4"/>
    <!-- Middle Arc -->
    <path d="M 310 135 C 345 150, 375 180, 390 215"
          fill="none" stroke="#F43F5E" stroke-width="7" stroke-linecap="round" opacity="0.75"/>
    <!-- Inner Accent Arc -->
    <path d="M 290 160 C 315 172, 340 195, 350 225"
          fill="none" stroke="#FB7185" stroke-width="8" stroke-linecap="round" opacity="0.95"/>

    <!-- Main Solid Chat Bubble Body -->
    <path d="M 150 150
             C 230 135, 310 165, 335 220
             C 355 268, 335 320, 285 345
             L 298 385
             C 301 394, 292 400, 284 395
             L 230 360
             C 170 365, 120 330, 105 275
             C 90 215, 110 158, 150 150 Z"
          fill="url(#v4_bubble)"/>

    <!-- Rim Light Sheen -->
    <path d="M 155 153
             C 225 140, 298 165, 325 212
             C 305 170, 240 155, 175 160
             C 140 162, 120 172, 110 182
             C 118 168, 135 156, 155 153 Z"
          fill="url(#v4_sheen)"/>

    <!-- Central Kinetic Bolt in Crisp White -->
    <path d="M 235 205
             L 208 255
             L 238 255
             L 195 322
             L 212 272
             L 182 272 Z"
          fill="#FFFFFF"
          opacity="0.98"/>
  </g>
</svg>'''

variations = [
    ('pushdm-opt1-kinetic-duo', svg_var1),
    ('pushdm-opt2-monogram-p', svg_var2),
    ('pushdm-opt3-origami-ribbon', svg_var3),
    ('pushdm-opt4-radar-pulse', svg_var4)
]

for name, svg in variations:
    svg_path = f'{brand_dir}/{name}.svg'
    png_path = f'{brand_dir}/{name}.png'
    with open(svg_path, 'w') as f:
        f.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=png_path, output_width=1024, output_height=1024)

# Bikin 1 gambar Showcase 4 Grid berdampingan (2x2) agar Kapten bisa bandingkan langsung
showcase_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1600" width="1600" height="1600">
  <defs>
    <radialGradient id="showcase_bg" cx="50%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#0F121C"/>
      <stop offset="100%" stop-color="#050609"/>
    </radialGradient>
  </defs>

  <rect width="1600" height="1600" fill="url(#showcase_bg)"/>

  <!-- Title Header -->
  <text x="800" y="110" font-family="'Inter', -apple-system, sans-serif" font-size="44" font-weight="800" fill="#FFFFFF" text-anchor="middle" letter-spacing="-1">PUSHDM — BRAND IDENTITY CONCEPT EXPLORATION</text>
  <text x="800" y="155" font-family="'Inter', -apple-system, sans-serif" font-size="20" font-weight="500" fill="#94A3B8" text-anchor="middle" letter-spacing="4">FOUR ARTISTIC TAKES ON INSTANT SOCIAL ENGAGEMENT</text>

  <!-- GRID 1: Top Left - Option 1 -->
  <g transform="translate(180, 220)">
    <g transform="scale(0.85)">{svg_var1[svg_var1.find('<rect width="512"'):svg_var1.find('</svg>')]}<!-- end --></g>
    <text x="217" y="480" font-family="'Inter', sans-serif" font-size="24" font-weight="700" fill="#FFFFFF" text-anchor="middle">OPTION 1: THE KINETIC DUO</text>
    <text x="217" y="512" font-family="'Inter', sans-serif" font-size="16" font-weight="400" fill="#94A3B8" text-anchor="middle">Dual Interlocking Bubbles (P + D Illusion)</text>
  </g>

  <!-- GRID 2: Top Right - Option 2 -->
  <g transform="translate(900, 220)">
    <g transform="scale(0.85)">{svg_var2[svg_var2.find('<rect width="512"'):svg_var2.find('</svg>')]}<!-- end --></g>
    <text x="217" y="480" font-family="'Inter', sans-serif" font-size="24" font-weight="700" fill="#FFFFFF" text-anchor="middle">OPTION 2: THE MONOGRAM 'P'</text>
    <text x="217" y="512" font-family="'Inter', sans-serif" font-size="16" font-weight="400" fill="#94A3B8" text-anchor="middle">Iconic Initial 'P' with Kinetic Negative-Space</text>
  </g>

  <!-- GRID 3: Bottom Left - Option 3 -->
  <g transform="translate(180, 880)">
    <g transform="scale(0.85)">{svg_var3[svg_var3.find('<rect width="512"'):svg_var3.find('</svg>')]}<!-- end --></g>
    <text x="217" y="480" font-family="'Inter', sans-serif" font-size="24" font-weight="700" fill="#FFFFFF" text-anchor="middle">OPTION 3: THE ORIGAMI RIBBON</text>
    <text x="217" y="512" font-family="'Inter', sans-serif" font-size="16" font-weight="400" fill="#94A3B8" text-anchor="middle">3D Folding Continuous Flow (Ultra-Luxury)</text>
  </g>

  <!-- GRID 4: Bottom Right - Option 4 -->
  <g transform="translate(900, 880)">
    <g transform="scale(0.85)">{svg_var4[svg_var4.find('<rect width="512"'):svg_var4.find('</svg>')]}<!-- end --></g>
    <text x="217" y="480" font-family="'Inter', sans-serif" font-size="24" font-weight="700" fill="#FFFFFF" text-anchor="middle">OPTION 4: THE RADAR PULSE</text>
    <text x="217" y="512" font-family="'Inter', sans-serif" font-size="16" font-weight="400" fill="#94A3B8" text-anchor="middle">Comment Antenna Arcs + Rapid Action Spark</text>
  </g>
</svg>'''

showcase_path = f'{brand_dir}/pushdm-showcase-4-options.png'
cairosvg.svg2png(bytestring=showcase_svg.encode(), write_to=showcase_path, output_width=1600, output_height=1600)

print('All 4 variations and comparison showcase generated successfully!')
