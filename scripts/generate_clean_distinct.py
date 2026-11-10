import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/real_distinct'
os.makedirs(out_dir, exist_ok=True)

# ==============================================================================
# OPSI A: "The Pure Overlapping Glass Bubbles" (Clean Modernist / Apple-Stripe Standard)
# Bentuk: 2 gelembung chat rounded murni yang tumpang tindih secara elegan.
# Satu gelembung mewakili 'Comment' (Inbound), satu lagi 'DM' (Outbound).
# Bersih, tanpa ornamen aneh, tanpa petir menusuk, murni bubble chat premium.
# Palet: Instagram Sunset Gradient (Magenta ke Peach) & Indigo.
# ==============================================================================
svg_a = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <!-- Background Canvas -->
    <rect id="bg" width="512" height="512" rx="124" fill="#0A0B10"/>
    
    <!-- Bubble 1: Deep Indigo Gradient (Incoming Comment) -->
    <linearGradient id="grad_indigo" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#4338CA"/>
    </linearGradient>

    <!-- Bubble 2: Instagram Sunset / Aurora Gradient (Instant DM Response) -->
    <linearGradient id="grad_sunset" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#EC4899"/>
      <stop offset="50%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#FB923C"/>
    </linearGradient>

    <!-- Subtle Soft Drop Shadow -->
    <filter id="soft_shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#000000" flood-opacity="0.6"/>
    </filter>
  </defs>

  <!-- Canvas Squircle -->
  <rect width="512" height="512" rx="124" fill="#0B0C12"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Back Bubble: Inbound Message / Comment (Top Left) -->
  <g>
    <!-- Rounded Chat Bubble with elegant curved tail -->
    <path d="M 160 140
             L 300 140
             C 345 140, 380 175, 380 220
             C 380 265, 345 300, 300 300
             L 200 300
             L 150 340
             C 142 346, 132 340, 134 330
             L 140 300
             L 160 300
             C 115 300, 80 265, 80 220
             C 80 175, 115 140, 160 140 Z"
          fill="url(#grad_indigo)"
          opacity="0.95"/>
    
    <!-- 3 Minimalist Clean Message Lines inside the comment bubble -->
    <rect x="140" y="195" width="140" height="12" rx="6" fill="#FFFFFF" opacity="0.4"/>
    <rect x="140" y="225" width="90" height="12" rx="6" fill="#FFFFFF" opacity="0.3"/>
  </g>

  <!-- Front Bubble: Outbound Instant DM (Bottom Right, Overlapping) -->
  <g filter="url(#soft_shadow)">
    <path d="M 230 210
             L 360 210
             C 405 210, 440 245, 440 290
             C 440 335, 405 370, 360 370
             L 340 370
             L 346 400
             C 348 410, 338 416, 330 410
             L 280 370
             L 230 370
             C 185 370, 150 335, 150 290
             C 150 245, 185 210, 230 210 Z"
          fill="url(#grad_sunset)"/>

    <!-- Direct Response Send Arrow / Forward Chevron inside Front Bubble -->
    <path d="M 275 265 L 315 290 L 275 315" 
          fill="none" 
          stroke="#FFFFFF" 
          stroke-width="16" 
          stroke-linecap="round" 
          stroke-linejoin="round"/>
  </g>
</svg>'''

# ==============================================================================
# OPSI B: "The Geometric Monogram P-Bubble" (Super-Clean / Bold Identity)
# Bentuk: Huruf 'P' tebal yang siluetnya menyatu dengan balon chat.
# Karakter: Sangat solid, authoritative, langsung terbaca sebagai brand "Push".
# Palet: Deep Dark Navy Canvas + Gradient Electric Violet to Cyan.
# ==============================================================================
svg_b = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="grad_p" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="50%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#06B6D4"/>
    </linearGradient>
    <filter id="p_shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000000" flood-opacity="0.6"/>
    </filter>
  </defs>

  <rect width="512" height="512" rx="124" fill="#080A10"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Central 'P' Bubble Mark -->
  <g transform="translate(15, 0)" filter="url(#p_shadow)">
    <!-- The Monogram 'P' fused with Speech Bubble Tail -->
    <path d="M 140 120
             L 280 120
             C 360 120, 415 170, 415 240
             C 415 310, 360 360, 280 360
             L 220 360
             L 220 400
             C 220 415, 205 422, 195 412
             L 155 372
             L 140 372
             L 140 400
             C 140 412, 130 420, 118 420
             C 106 420, 96 412, 96 400
             L 96 144
             C 96 130, 106 120, 120 120
             L 140 120 Z"
          fill="url(#grad_p)"/>

    <!-- Inner Negative Space forming clean conversation eye -->
    <rect x="180" y="180" width="115" height="100" rx="36" fill="#080A10"/>

    <!-- Subtle Dot in the eye: Sent Indicator -->
    <circle cx="237" cy="230" r="18" fill="#FFFFFF"/>
  </g>
</svg>'''

# ==============================================================================
# OPSI C: "The Continuous Line / Infinite Chat" (Linear/Vercel Aesthetic)
# Bentuk: Garis kontur tebal minimalis berbentuk balon chat yang mengalir
# tanpa putus, melambangkan siklus interaksi tanpa henti (Comment -> Auto DM -> Conversion).
# Karakter: Sangat berkelas, tidak ramai, timeless, gaya developer-first.
# Palet: Dark Slate + Gradient Neon Coral to Fuchsia.
# ==============================================================================
svg_c = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="grad_line" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="50%" stop-color="#EC4899"/>
      <stop offset="100%" stop-color="#8B5CF6"/>
    </linearGradient>
  </defs>

  <rect width="512" height="512" rx="124" fill="#090A0F"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Minimalist Clean Chat Contour -->
  <g transform="translate(0, 0)">
    <!-- Smooth continuous speech bubble outline -->
    <path d="M 256 120
             C 350 120, 416 175, 416 250
             C 416 325, 350 380, 256 380
             C 225 380, 195 372, 170 360
             L 110 385
             C 100 389, 90 380, 93 370
             L 105 325
             C 90 303, 80 278, 80 250
             C 80 175, 146 120, 240 120 Z"
          fill="none"
          stroke="url(#grad_line)"
          stroke-width="36"
          stroke-linecap="round"
          stroke-linejoin="round"/>

    <!-- Inside the loop: 2 horizontal pill indicators for direct messaging -->
    <rect x="180" y="225" width="150" height="22" rx="11" fill="#FFFFFF" opacity="0.95"/>
    <rect x="180" y="265" width="95" height="22" rx="11" fill="#FFFFFF" opacity="0.4"/>
  </g>
</svg>'''

# ==============================================================================
# OPSI D: "The Dynamic Cursor Bubble" (Direct Click / Social Automation)
# Bentuk: Balon chat modern di mana ekornya berubah menjadi kursor panah klik / send.
# Makna: Otomatisasi langsung setiap aksi klik & komentar audiens.
# Karakter: Interaktif, modern SaaS, sangat fungsional.
# Palet: Charcoal + Electric Cyan & Emerald.
# ==============================================================================
svg_d = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="grad_cursor" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
    <filter id="d_shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#000000" flood-opacity="0.6"/>
    </filter>
  </defs>

  <rect width="512" height="512" rx="124" fill="#0A0D14"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <g transform="translate(0, 0)" filter="url(#d_shadow)">
    <!-- Solid Rounded Bubble with Tail forming a precision click/arrow -->
    <path d="M 160 130
             L 340 130
             C 410 130, 430 180, 430 250
             C 430 320, 390 365, 320 365
             L 260 365
             L 220 420
             C 212 430, 196 426, 198 412
             L 205 365
             L 160 365
             C 90 365, 70 320, 70 250
             C 70 180, 90 130, 160 130 Z"
          fill="url(#grad_cursor)"/>

    <!-- Subtle White Chat Icon Cutout in the center -->
    <circle cx="210" cy="245" r="16" fill="#0A0D14"/>
    <circle cx="260" cy="245" r="16" fill="#0A0D14"/>
    <circle cx="310" cy="245" r="16" fill="#0A0D14"/>
  </g>
</svg>'''

distinct_opts = [
    ('option-a-glass-duo', svg_a),
    ('option-b-monogram-p', svg_b),
    ('option-c-linear-loop', svg_c),
    ('option-d-cursor-bubble', svg_d),
]

for name, svg in distinct_opts:
    svg_p = f'{out_dir}/{name}.svg'
    png_p = f'{out_dir}/{name}.png'
    with open(svg_p, 'w') as f:
        f.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=png_p, output_width=1024, output_height=1024)

# Bikin 1 lembar komparasi 2x2 yang bersih
showcase_clean = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1600" width="1600" height="1600">
  <rect width="1600" height="1600" fill="#07080C"/>

  <!-- Title -->
  <text x="800" y="110" font-family="'Inter', -apple-system, sans-serif" font-size="38" font-weight="700" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.5">PUSHDM — 4 CLEAN LOGO CONCEPTS</text>
  <text x="800" y="150" font-family="'Inter', -apple-system, sans-serif" font-size="16" font-weight="500" fill="#64748B" text-anchor="middle" letter-spacing="3">ACCORDING TO LOGO-DESIGN SKILL STANDARDS</text>

  <!-- Box 1 -->
  <g transform="translate(180, 210)">
    <g transform="scale(0.85)">{svg_a[svg_a.find('<rect width="512"'):svg_a.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">A. THE DUAL OVERLAP</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#94A3B8" text-anchor="middle">Comment (Indigo) to Instant DM (Sunset Coral)</text>
  </g>

  <!-- Box 2 -->
  <g transform="translate(900, 210)">
    <g transform="scale(0.85)">{svg_b[svg_b.find('<rect width="512"'):svg_b.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">B. THE 'P' MONOGRAM BUBBLE</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#94A3B8" text-anchor="middle">Bold Monogram 'P' Fused with Chat Silhouette</text>
  </g>

  <!-- Box 3 -->
  <g transform="translate(180, 870)">
    <g transform="scale(0.85)">{svg_c[svg_c.find('<rect width="512"'):svg_c.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">C. THE CONTINUOUS LOOP</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#94A3B8" text-anchor="middle">Linear Aesthetic • Clean Vector Line Contour</text>
  </g>

  <!-- Box 4 -->
  <g transform="translate(900, 870)">
    <g transform="scale(0.85)">{svg_d[svg_d.find('<rect width="512"'):svg_d.find('</svg>')]}<!-- end --></g>
    <text x="217" y="475" font-family="'Inter', sans-serif" font-size="22" font-weight="700" fill="#FFFFFF" text-anchor="middle">D. THE DISPATCH BUBBLE</text>
    <text x="217" y="505" font-family="'Inter', sans-serif" font-size="15" font-weight="400" fill="#94A3B8" text-anchor="middle">Precision Action Tail • Electric Cyan &amp; Emerald</text>
  </g>
</svg>'''

showcase_f = f'{out_dir}/pushdm-clean-showcase.png'
cairosvg.svg2png(bytestring=showcase_clean.encode(), write_to=showcase_f, output_width=1600, output_height=1600)
print('Clean options generated!')
