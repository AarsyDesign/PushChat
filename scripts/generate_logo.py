import cairosvg
import os

# Konsep: Bubble chat artistik interlocking & origami-fold modern
# Dua bubble percakapan yang saling mengait membentuk monogram huruf "P" dan "D" secara subtil,
# dengan aksen "lightning / spark dynamic" di ekor bubble melambangkan automasi instan.

svg_app_icon = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <!-- Background Canvas Gradient: Deep Obsidian Luxe -->
    <radialGradient id="bgGlow" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#141926"/>
      <stop offset="100%" stop-color="#080A0F"/>
    </radialGradient>

    <!-- Vibrant Gradient 1: Electric Indigo / Purple (Core DM) -->
    <linearGradient id="primaryGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7C3AED"/>
      <stop offset="50%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>

    <!-- Vibrant Gradient 2: Sunset Coral / Magenta (Trigger / Comment) -->
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#EC4899"/>
      <stop offset="60%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#FB923C"/>
    </linearGradient>

    <!-- Glass Reflection Highlight -->
    <linearGradient id="glassSheen" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.35"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>

    <!-- Drop Shadows for Dimensional Depth -->
    <filter id="softGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="16" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>

  <!-- Background App Rounded Squircle -->
  <rect width="512" height="512" rx="128" fill="url(#bgGlow)"/>
  <rect width="508" height="508" x="2" y="2" rx="126" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Subtle Ambient Glow under the mark -->
  <circle cx="230" cy="230" r="130" fill="#6366F1" opacity="0.22" filter="url(#softGlow)"/>
  <circle cx="300" cy="290" r="110" fill="#F43F5E" opacity="0.18" filter="url(#softGlow)"/>

  <!-- LOGOMARK GROUP -->
  <g transform="translate(16, 8)">
    <!-- Primary Outer Bubble (Indigo/Blue: Represents Direct Message Delivery & Security) -->
    <!-- Smooth organic squircle bubble with artistic sweep tail -->
    <path d="M 170 120
             C 240 120, 350 125, 370 185
             C 388 238, 360 290, 310 320
             L 325 365
             C 328 375, 318 382, 309 376
             L 252 336
             C 210 345, 140 335, 120 280
             C 95 210, 115 120, 170 120 Z"
          fill="url(#primaryGrad)"/>

    <!-- Dynamic Glass Sheen Arc across Primary Bubble -->
    <path d="M 170 124
             C 238 124, 340 129, 362 186
             C 370 208, 365 235, 350 255
             C 320 180, 240 145, 155 145
             C 142 145, 130 147, 122 150
             C 128 133, 146 124, 170 124 Z"
          fill="url(#glassSheen)"/>

    <!-- Intersecting Secondary Bubble (Coral/Rose: Represents Incoming Trigger/Comment) -->
    <!-- Elegantly nested, creates an optical 'P' & 'D' overlap -->
    <path d="M 270 210
             C 335 210, 385 245, 385 295
             C 385 342, 340 380, 280 380
             C 260 380, 242 375, 226 367
             L 190 388
             C 181 393, 172 384, 176 375
             L 186 345
             C 172 331, 165 314, 165 295
             C 165 245, 212 210, 270 210 Z"
          fill="url(#accentGrad)"
          opacity="0.94"/>

    <!-- Central Kinetic Pulse: 3 Geometric Automation Dots (Clean minimal rhythm) -->
    <!-- Echoing real chat typing, but styled as high-tech glowing gems -->
    <circle cx="235" cy="295" r="10" fill="#FFFFFF" opacity="0.95"/>
    <circle cx="275" cy="295" r="10" fill="#FFFFFF" opacity="0.95"/>
    <circle cx="315" cy="295" r="10" fill="#FFFFFF" opacity="0.95"/>

    <!-- Modernist Lightning/Fast Forward Cutout in the intersection (Micro-detail) -->
    <path d="M 235 200 L 260 200 L 245 228 L 275 228 L 230 270 L 240 238 L 222 238 Z"
          fill="#FFFFFF"
          opacity="0.9"
          filter="url(#softGlow)"/>
  </g>
</svg>'''

# 2. Horizontal Master Lockup: Logo Mark + Typographic Wordmark
svg_horizontal_lockup = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400">
  <defs>
    <radialGradient id="bgH" cx="20%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#111522"/>
      <stop offset="100%" stop-color="#080A0F"/>
    </radialGradient>
    <linearGradient id="pGradH" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7C3AED"/>
      <stop offset="50%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>
    <linearGradient id="aGradH" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#EC4899"/>
      <stop offset="60%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#FB923C"/>
    </linearGradient>
    <linearGradient id="txtGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="70%" stop-color="#E2E8F0"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
  </defs>

  <rect width="1200" height="400" fill="url(#bgH)"/>

  <!-- EMBLEM on the Left (Optical Box: 320x320 at x=80, y=40) -->
  <g transform="translate(60, 20) scale(0.68)">
    <!-- Primary Bubble -->
    <path d="M 170 120 C 240 120, 350 125, 370 185 C 388 238, 360 290, 310 320 L 325 365 C 328 375, 318 382, 309 376 L 252 336 C 210 345, 140 335, 120 280 C 95 210, 115 120, 170 120 Z"
          fill="url(#pGradH)"/>
    <!-- Overlapping Secondary Bubble -->
    <path d="M 270 210 C 335 210, 385 245, 385 295 C 385 342, 340 380, 280 380 C 260 380, 242 375, 226 367 L 190 388 C 181 393, 172 384, 176 375 L 186 345 C 172 331, 165 314, 165 295 C 165 245, 212 210, 270 210 Z"
          fill="url(#aGradH)" opacity="0.95"/>
    <!-- Glowing 3 Dots -->
    <circle cx="235" cy="295" r="10" fill="#FFFFFF"/>
    <circle cx="275" cy="295" r="10" fill="#FFFFFF"/>
    <circle cx="315" cy="295" r="10" fill="#FFFFFF"/>
    <!-- Lightning Fast-Forward Spark -->
    <path d="M 235 200 L 260 200 L 245 228 L 275 228 L 230 270 L 240 238 L 222 238 Z" fill="#FFFFFF" opacity="0.95"/>
  </g>

  <!-- Elegant Vertical Hairline Divider -->
  <line x1="390" y1="110" x2="390" y2="290" stroke="#334155" stroke-width="2" stroke-linecap="round"/>

  <!-- Wordmark & Typography on Right -->
  <g transform="translate(440, 0)">
    <!-- Brand Name: PushDM -->
    <text x="0" y="210" 
          font-family="'Inter', 'Liberation Sans', -apple-system, sans-serif" 
          font-size="92" 
          font-weight="800" 
          letter-spacing="-2" 
          fill="url(#txtGrad)">Push<tspan fill="#6366F1">DM</tspan></text>

    <!-- Subtitle: Brand Authority Tagline -->
    <text x="4" y="260" 
          font-family="'Inter', 'Liberation Sans', -apple-system, sans-serif" 
          font-size="20" 
          font-weight="600" 
          letter-spacing="6" 
          fill="#94A3B8">INSTANT ENGAGEMENT AUTOMATION</text>
  </g>
</svg>'''

output_dir = '/opt/data/work/pushchat/static/brand'
os.makedirs(output_dir, exist_ok=True)

with open(f'{output_dir}/pushdm-icon.svg', 'w') as f:
    f.write(svg_app_icon)

with open(f'{output_dir}/pushdm-lockup.svg', 'w') as f:
    f.write(svg_horizontal_lockup)

cairosvg.svg2png(bytestring=svg_app_icon.encode(), write_to=f'{output_dir}/pushdm-icon.png', output_width=1024, output_height=1024)
cairosvg.svg2png(bytestring=svg_horizontal_lockup.encode(), write_to=f'{output_dir}/pushdm-lockup.png', output_width=2400, output_height=800)

print('Brand assets generated successfully!')
