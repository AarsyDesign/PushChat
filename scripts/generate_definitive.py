import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/definitive'
os.makedirs(out_dir, exist_ok=True)

# ==============================================================================
# THE DEFINITIVE PUSHDM LOGO: "The Comment-to-DM Symphony"
# 
# Cerita & Filosofi Visual:
# 1. Bubble 1 (Belakang, kiri atas): Mewakili Komentar Audien di Medsos.
#    Warna: Deep Indigo & Royal Violet (#6366F1 -> #4338CA).
#    Aksen: 3 titik percakapan minimalis (...) yang tenang.
# 
# 2. Bubble 2 (Depan, kanan bawah): Mewakili Pengiriman Pesan Langsung (Push DM).
#    Warna: Vibrant Social Sunset (#EC4899 -> #F43F5E -> #FB923C).
#    Aksen: Ikon Direct Send / Kursor Panah tajam berwarna putih bersih.
#
# Bentuk: Geometri squircle-chat yang sangat halus, proporsional, berkelas (classy),
# tanpa ornamen ruwet, bayangan lembut, dan kontras tinggi.
# ==============================================================================

svg_definitive_icon = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <!-- Background Canvas -->
    <radialGradient id="canvasBg" cx="50%" cy="25%" r="80%">
      <stop offset="0%" stop-color="#131722"/>
      <stop offset="60%" stop-color="#0A0C12"/>
      <stop offset="100%" stop-color="#040508"/>
    </radialGradient>

    <!-- Bubble 1: Royal Indigo Gradient -->
    <linearGradient id="indigoBubble" x1="15%" y1="15%" x2="85%" y2="85%">
      <stop offset="0%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3730A3"/>
    </linearGradient>

    <!-- Bubble 2: Radiant Instagram Sunset Gradient -->
    <linearGradient id="sunsetBubble" x1="10%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="45%" stop-color="#EC4899"/>
      <stop offset="100%" stop-color="#FB923C"/>
    </linearGradient>

    <!-- Natural Ambient Lighting & Soft Shadows -->
    <filter id="floatShadow" x="-20%" y="-20%" width="150%" height="150%">
      <feDropShadow dx="-4" dy="16" stdDeviation="18" flood-color="#000000" flood-opacity="0.75"/>
    </filter>

    <filter id="backdropGlow" x="-25%" y="-25%" width="150%" height="150%">
      <feGaussianBlur stdDeviation="32" result="blur"/>
    </filter>

    <!-- Subtle Top Rim Sheen for tactile depth -->
    <linearGradient id="topSheen" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.32"/>
      <stop offset="60%" stop-color="#FFFFFF" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <!-- Base App Squircle Container (iOS / macOS Standard) -->
  <rect width="512" height="512" rx="124" fill="url(#canvasBg)"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Atmospheric Glow in Background -->
  <circle cx="190" cy="190" r="130" fill="#4F46E5" opacity="0.22" filter="url(#backdropGlow)"/>
  <circle cx="320" cy="310" r="130" fill="#F43F5E" opacity="0.22" filter="url(#backdropGlow)"/>

  <!-- ==================== THE ARTWORK ==================== -->
  
  <!-- 1. INBOUND COMMENT BUBBLE (Audience Interaction - Top Left) -->
  <g id="comment-bubble">
    <!-- Bubble Path with smooth organic tail pointing down-left -->
    <path d="M 155 125
             C 235 125, 335 135, 335 220
             C 335 275, 290 315, 230 322
             L 175 358
             C 166 364, 155 357, 157 346
             L 162 322
             C 105 318, 75 275, 75 220
             C 75 145, 115 125, 155 125 Z"
          fill="url(#indigoBubble)"/>

    <!-- Subtle Rim Light -->
    <path d="M 155 127
             C 230 127, 328 137, 330 215
             C 305 145, 220 135, 155 135
             C 118 135, 95 145, 82 155
             C 92 135, 122 127, 155 127 Z"
          fill="url(#topSheen)"/>

    <!-- Three Minimalist Conversation Dots (...) -->
    <circle cx="150" cy="215" r="12" fill="#FFFFFF" opacity="0.75"/>
    <circle cx="185" cy="215" r="12" fill="#FFFFFF" opacity="0.75"/>
    <circle cx="220" cy="215" r="12" fill="#FFFFFF" opacity="0.75"/>
  </g>

  <!-- 2. OUTBOUND AUTOMATED DM BUBBLE (Instant Direct Push - Bottom Right, Floating) -->
  <g id="dm-bubble" filter="url(#floatShadow)">
    <!-- Bubble Path with elegant tail pointing down-right -->
    <path d="M 240 185
             C 325 185, 435 195, 435 285
             C 435 345, 385 390, 310 392
             L 335 432
             C 339 440, 329 447, 321 441
             L 268 400
             C 190 398, 170 348, 170 285
             C 170 205, 205 185, 240 185 Z"
          fill="url(#sunsetBubble)"/>

    <!-- Subtle Rim Light -->
    <path d="M 240 187
             C 320 187, 428 197, 430 280
             C 405 205, 315 197, 240 197
             C 208 197, 188 206, 178 215
             C 188 195, 215 187, 240 187 Z"
          fill="url(#topSheen)"/>

    <!-- Precision Paper Dart / Direct Send Icon (Clean & Confident) -->
    <g transform="translate(262, 245)">
      <!-- Master Send Dart Path: Perfectly proportioned, crisp angles -->
      <path d="M 78 40
               L 12 8
               C 8 6, 2 9, 4 15
               L 16 38
               L 48 40
               L 16 42
               L 4 65
               C 2 71, 8 74, 12 72
               L 78 40 Z"
            fill="#FFFFFF"/>
    </g>
  </g>
</svg>'''

# Master Horizontal Lockup with Outlined Typography
svg_definitive_lockup = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 420" width="1280" height="420">
  <defs>
    <radialGradient id="hCanvasBg" cx="20%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#121520"/>
      <stop offset="100%" stop-color="#050609"/>
    </radialGradient>
    <linearGradient id="hIndigo" x1="15%" y1="15%" x2="85%" y2="85%">
      <stop offset="0%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3730A3"/>
    </linearGradient>
    <linearGradient id="hSunset" x1="10%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="45%" stop-color="#EC4899"/>
      <stop offset="100%" stop-color="#FB923C"/>
    </linearGradient>
    <filter id="hShadow" x="-20%" y="-20%" width="150%" height="150%">
      <feDropShadow dx="-4" dy="12" stdDeviation="14" flood-color="#000000" flood-opacity="0.75"/>
    </filter>
  </defs>

  <rect width="1280" height="420" fill="url(#hCanvasBg)"/>

  <!-- Emblem on Left -->
  <g transform="translate(50, 25) scale(0.72)">
    <!-- Back Bubble (Comment) -->
    <path d="M 155 125 C 235 125, 335 135, 335 220 C 335 275, 290 315, 230 322 L 175 358 C 166 364, 155 357, 157 346 L 162 322 C 105 318, 75 275, 75 220 C 75 145, 115 125, 155 125 Z"
          fill="url(#hIndigo)"/>
    <circle cx="150" cy="215" r="12" fill="#FFFFFF" opacity="0.75"/>
    <circle cx="185" cy="215" r="12" fill="#FFFFFF" opacity="0.75"/>
    <circle cx="220" cy="215" r="12" fill="#FFFFFF" opacity="0.75"/>

    <!-- Front Bubble (DM) -->
    <g filter="url(#hShadow)">
      <path d="M 240 185 C 325 185, 435 195, 435 285 C 435 345, 385 390, 310 392 L 335 432 C 339 440, 329 447, 321 441 L 268 400 C 190 398, 170 348, 170 285 C 170 205, 205 185, 240 185 Z"
            fill="url(#hSunset)"/>
      <g transform="translate(262, 245)">
        <path d="M 78 40 L 12 8 C 8 6, 2 9, 4 15 L 16 38 L 48 40 L 16 42 L 4 65 C 2 71, 8 74, 12 72 L 78 40 Z"
              fill="#FFFFFF"/>
      </g>
    </g>
  </g>

  <!-- Vertical Divider Hairline -->
  <line x1="410" y1="120" x2="410" y2="300" stroke="#334155" stroke-width="2" stroke-linecap="round"/>

  <!-- Brand Typography -->
  <g transform="translate(460, 0)">
    <text x="0" y="215" 
          font-family="'Inter', 'Liberation Sans', -apple-system, sans-serif" 
          font-size="94" 
          font-weight="800" 
          letter-spacing="-2" 
          fill="#FFFFFF">Push<tspan fill="#F43F5E">DM</tspan></text>

    <text x="4" y="270" 
          font-family="'Inter', 'Liberation Sans', -apple-system, sans-serif" 
          font-size="20" 
          font-weight="600" 
          letter-spacing="6" 
          fill="#94A3B8">COMMENT-TO-DM AUTOMATION</text>
  </g>
</svg>'''

# Simpan SVG
svg_icon_path = f'{out_dir}/pushdm-icon.svg'
svg_lockup_path = f'{out_dir}/pushdm-lockup.svg'
with open(svg_icon_path, 'w') as f:
    f.write(svg_definitive_icon)
with open(svg_lockup_path, 'w') as f:
    f.write(svg_definitive_lockup)

# Render PNG High-Res
png_icon_path = f'{out_dir}/pushdm-icon-1024.png'
png_lockup_path = f'{out_dir}/pushdm-lockup-2560.png'
cairosvg.svg2png(bytestring=svg_definitive_icon.encode(), write_to=png_icon_path, output_width=1024, output_height=1024)
cairosvg.svg2png(bytestring=svg_definitive_lockup.encode(), write_to=png_lockup_path, output_width=2560, output_height=840)

print('Definitive brand identity generated successfully!')
