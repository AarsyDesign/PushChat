import cairosvg
import os

# Konsep Pure Classy & Timeless: "The Kinetic Ribbon Chat / Mobius Loop"
# Dua gelembung chat modern yang menyatu membentuk huruf 'P' dan 'D' secara organik
# dengan ekor chat dinamis yang meliuk bersih (aerodinamis), pencahayaan ultra-sleek,
# tanpa elemen ganda yang bertabrakan.

svg_icon_v2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <!-- Background Canvas: Deep Obsidian Night -->
    <radialGradient id="canvasGlow" cx="50%" cy="25%" r="75%">
      <stop offset="0%" stop-color="#161B26"/>
      <stop offset="60%" stop-color="#0B0D13"/>
      <stop offset="100%" stop-color="#050608"/>
    </radialGradient>

    <!-- Luxury Tech Gradient: Electric Violet into Vivid Iris Blue -->
    <linearGradient id="violetToBlue" x1="15%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="45%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>

    <!-- Punchy Aurora Coral Gradient: High-Energy Social Interaction -->
    <linearGradient id="auroraCoral" x1="10%" y1="15%" x2="90%" y2="85%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="55%" stop-color="#FB7185"/>
      <stop offset="100%" stop-color="#FDA4AF"/>
    </linearGradient>

    <!-- Pure Sleek Glass Highlight (Consistent Light Source from Top-Left) -->
    <linearGradient id="topSheen" x1="30%" y1="0%" x2="70%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.45"/>
      <stop offset="40%" stop-color="#FFFFFF" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>

    <!-- Dynamic Soft Shadow under overlapping bubble -->
    <filter id="overlapDrop" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="-6" dy="12" stdDeviation="16" flood-color="#050608" flood-opacity="0.65"/>
    </filter>

    <!-- Ambient Glow beneath mark -->
    <filter id="brandGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="24" result="blur"/>
    </filter>
  </defs>

  <!-- Base App Icon Container (Apple Squircle curvature) -->
  <rect width="512" height="512" rx="124" fill="url(#canvasGlow)"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.09" stroke-width="2"/>

  <!-- Subtle Atmospheric Backdrop Light -->
  <circle cx="210" cy="220" r="140" fill="#6366F1" opacity="0.25" filter="url(#brandGlow)"/>
  <circle cx="310" cy="300" r="120" fill="#F43F5E" opacity="0.20" filter="url(#brandGlow)"/>

  <!-- ==================== LOGOMARK CENTERPIECE ==================== -->
  <g transform="translate(0, 0)">
    <!-- 1. BASE BUBBLE (Electric Indigo / Violet) -->
    <!-- Perfectly continuous Bezier curve representing the Incoming Message / Audience Community -->
    <path d="M 180 125
             C 275 125, 365 155, 365 240
             C 365 295, 325 340, 260 350
             L 215 390
             C 205 398, 192 390, 195 378
             L 202 346
             C 140 338, 105 290, 105 240
             C 105 160, 140 125, 180 125 Z"
          fill="url(#violetToBlue)"/>

    <!-- Sleek Top Rim Reflection on Base Bubble -->
    <path d="M 180 128
             C 270 128, 355 156, 358 238
             C 340 168, 260 142, 175 142
             C 145 142, 122 148, 110 155
             C 118 138, 145 128, 180 128 Z"
          fill="url(#topSheen)"/>

    <!-- 2. FOREGROUND KINETIC BUBBLE (Aurora Rose / Coral) -->
    <!-- Represents the Outgoing Direct Push Response (Interlocking optical P & D) -->
    <path d="M 330 185
             C 395 185, 420 230, 420 275
             C 420 340, 360 380, 290 380
             C 270 380, 252 374, 238 366
             L 205 385
             C 197 389, 188 382, 192 373
             L 200 348
             C 185 332, 175 310, 175 275
             C 175 220, 235 185, 330 185 Z"
          fill="url(#auroraCoral)"
          filter="url(#overlapDrop)"/>

    <!-- Sleek Reflection on Foreground Bubble -->
    <path d="M 330 188
             C 390 188, 412 228, 414 268
             C 395 215, 335 198, 255 198
             C 220 198, 195 204, 182 210
             C 190 196, 230 188, 330 188 Z"
          fill="url(#topSheen)"/>

    <!-- 3. CENTRAL KINETIC SPARK (The Instant Automation Core) -->
    <!-- A single, razor-sharp negative space lightning ray cutting through with supreme precision -->
    <path d="M 292 230
             L 272 268
             L 298 268
             L 262 325
             L 274 282
             L 250 282 Z"
          fill="#FFFFFF"
          opacity="0.96"/>
  </g>
</svg>'''

# 2. Horizontal Master Lockup with Typography (Full Wordmark)
svg_lockup_v2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 420" width="1240" height="420">
  <defs>
    <radialGradient id="bgH2" cx="20%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#141824"/>
      <stop offset="100%" stop-color="#07080D"/>
    </radialGradient>
    <linearGradient id="vGradH2" x1="15%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="45%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>
    <linearGradient id="cGradH2" x1="10%" y1="15%" x2="90%" y2="85%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="55%" stop-color="#FB7185"/>
      <stop offset="100%" stop-color="#FDA4AF"/>
    </linearGradient>
    <linearGradient id="txtGradH" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="70%" stop-color="#F1F5F9"/>
      <stop offset="100%" stop-color="#CBD5E1"/>
    </linearGradient>
    <filter id="overlapDropH" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="-4" dy="8" stdDeviation="12" flood-color="#050608" flood-opacity="0.6"/>
    </filter>
  </defs>

  <rect width="1240" height="420" fill="url(#bgH2)"/>

  <!-- EMBLEM on the Left -->
  <g transform="translate(60, 30) scale(0.72)">
    <!-- Base Bubble -->
    <path d="M 180 125 C 275 125, 365 155, 365 240 C 365 295, 325 340, 260 350 L 215 390 C 205 398, 192 390, 195 378 L 202 346 C 140 338, 105 290, 105 240 C 105 160, 140 125, 180 125 Z"
          fill="url(#vGradH2)"/>
    <!-- Foreground Bubble -->
    <path d="M 330 185 C 395 185, 420 230, 420 275 C 420 340, 360 380, 290 380 C 270 380, 252 374, 238 366 L 205 385 C 197 389, 188 382, 192 373 L 200 348 C 185 332, 175 310, 175 275 C 175 220, 235 185, 330 185 Z"
          fill="url(#cGradH2)"
          filter="url(#overlapDropH)"/>
    <!-- Precision Lightning Bolt -->
    <path d="M 292 230 L 272 268 L 298 268 L 262 325 L 274 282 L 250 282 Z"
          fill="#FFFFFF"
          opacity="0.96"/>
  </g>

  <!-- Vertical Hairline Divider -->
  <line x1="410" y1="120" x2="410" y2="300" stroke="#334155" stroke-width="2" stroke-linecap="round"/>

  <!-- Wordmark Section -->
  <g transform="translate(460, 0)">
    <!-- Primary Brand: PushDM -->
    <text x="0" y="215" 
          font-family="'Inter', 'Liberation Sans', -apple-system, sans-serif" 
          font-size="96" 
          font-weight="800" 
          letter-spacing="-2" 
          fill="url(#txtGradH)">Push<tspan fill="#6366F1">DM</tspan></text>

    <!-- Authority Subtitle -->
    <text x="4" y="270" 
          font-family="'Inter', 'Liberation Sans', -apple-system, sans-serif" 
          font-size="20" 
          font-weight="600" 
          letter-spacing="7" 
          fill="#94A3B8">INSTANT SOCIAL ENGAGEMENT</text>
  </g>
</svg>'''

output_dir = '/opt/data/work/pushchat/static/brand'
with open(f'{output_dir}/pushdm-icon-v2.svg', 'w') as f:
    f.write(svg_icon_v2)

with open(f'{output_dir}/pushdm-lockup-v2.svg', 'w') as f:
    f.write(svg_lockup_v2)

cairosvg.svg2png(bytestring=svg_icon_v2.encode(), write_to=f'{output_dir}/pushdm-icon-v2.png', output_width=1024, output_height=1024)
cairosvg.svg2png(bytestring=svg_lockup_v2.encode(), write_to=f'{output_dir}/pushdm-lockup-v2.png', output_width=2480, output_height=840)

print('V2 Master Brand assets generated successfully!')
