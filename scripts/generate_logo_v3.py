import cairosvg
import os

# Versi V3 FINAL PERFECTION:
# 1. Pertemuan ekor gelembung dirapikan sempurna (tidak ada ekor tanggung menyembul).
# 2. Pantulan glossy konsisten 100% matte-sheen dari sudut kiri-atas yang sama di kedua bubble.
# 3. Simbol kilat ultra-presisi di tengah bobot visual.
# 4. Tersedia format App Icon Squircle (512x512) dan Full-Bleed Square (1024x1024) untuk Meta Developer / App Store.

svg_master_clean = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <!-- Background Canvas: Deep Obsidian Night -->
    <radialGradient id="canvasGlow" cx="50%" cy="25%" r="75%">
      <stop offset="0%" stop-color="#161B26"/>
      <stop offset="60%" stop-color="#0B0D13"/>
      <stop offset="100%" stop-color="#050608"/>
    </radialGradient>

    <!-- Luxury Tech Gradient: Electric Violet into Vivid Indigo Blue -->
    <linearGradient id="vGrad" x1="15%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="50%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>

    <!-- Aurora Coral / Rose Gradient -->
    <linearGradient id="cGrad" x1="10%" y1="15%" x2="90%" y2="85%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="55%" stop-color="#FB7185"/>
      <stop offset="100%" stop-color="#FDA4AF"/>
    </linearGradient>

    <!-- Unified Matte-Gloss Top Reflection -->
    <linearGradient id="sheenGrad" x1="25%" y1="0%" x2="75%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.38"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>

    <!-- Drop Shadow on overlapping bubble -->
    <filter id="cleanDrop" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="-6" dy="10" stdDeviation="14" flood-color="#030508" flood-opacity="0.7"/>
    </filter>

    <!-- Ambient backdrop glow -->
    <filter id="softAmbience" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="28" result="blur"/>
    </filter>
  </defs>

  <!-- Base App Squircle Container -->
  <rect width="512" height="512" rx="124" fill="url(#canvasGlow)"/>
  <rect width="508" height="508" x="2" y="2" rx="122" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>

  <!-- Atmospheric Glow -->
  <circle cx="210" cy="220" r="140" fill="#6366F1" opacity="0.22" filter="url(#softAmbience)"/>
  <circle cx="310" cy="300" r="120" fill="#F43F5E" opacity="0.18" filter="url(#softAmbience)"/>

  <!-- ==================== LOGOMARK ==================== -->
  <g id="logomark">
    <!-- 1. BASE BUBBLE (Left/Top - Incoming Audience Trigger) -->
    <!-- Unified tail pointing gracefully towards left corner, no dangling collision -->
    <path d="M 175 130
             C 270 130, 360 160, 360 245
             C 360 295, 320 338, 255 348
             C 220 354, 180 348, 145 330
             L 105 348
             C 98 351, 90 344, 93 336
             L 106 302
             C 96 285, 90 265, 90 245
             C 90 165, 130 130, 175 130 Z"
          fill="url(#vGrad)"/>

    <!-- Subtle Matte Rim Highlight on Base Bubble -->
    <path d="M 175 133
             C 265 133, 350 162, 353 242
             C 335 172, 255 146, 170 146
             C 135 146, 110 154, 96 162
             C 105 144, 135 133, 175 133 Z"
          fill="url(#sheenGrad)"/>

    <!-- 2. FOREGROUND BUBBLE (Right/Bottom - Instant Outgoing DM) -->
    <!-- Tail cleanly positioned and separated with drop shadow -->
    <path d="M 325 190
             C 390 190, 420 232, 420 280
             C 420 345, 360 385, 290 385
             C 268 385, 248 379, 232 370
             L 195 388
             C 187 392, 178 385, 182 376
             L 191 350
             C 176 333, 168 310, 168 280
             C 168 222, 230 190, 325 190 Z"
          fill="url(#cGrad)"
          filter="url(#cleanDrop)"/>

    <!-- Harmonized Matte Top Sheen on Foreground Bubble -->
    <path d="M 325 193
             C 385 193, 412 232, 414 274
             C 395 220, 335 202, 255 202
             C 215 202, 188 209, 175 216
             C 185 201, 225 193, 325 193 Z"
          fill="url(#sheenGrad)"/>

    <!-- 3. CENTRAL KINETIC SPARK (Pure Razor-Sharp Lightning) -->
    <!-- Perfectly balanced, instantly readable at any size -->
    <path d="M 292 236
             L 272 274
             L 298 274
             L 262 331
             L 274 288
             L 250 288 Z"
          fill="#FFFFFF"
          opacity="0.98"/>
  </g>
</svg>'''

# Full-bleed square for App Stores / Meta App Icon (1024x1024 flat)
svg_square_full = svg_master_clean.replace('rx="124"', 'rx="0"').replace('rx="122"', 'rx="0"')

# Horizontal Lockup Master
svg_lockup_v3 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 420" width="1260" height="420">
  <defs>
    <radialGradient id="bgH3" cx="20%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#141824"/>
      <stop offset="100%" stop-color="#07080D"/>
    </radialGradient>
    <linearGradient id="vGradH3" x1="15%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="50%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#3B82F6"/>
    </linearGradient>
    <linearGradient id="cGradH3" x1="10%" y1="15%" x2="90%" y2="85%">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="55%" stop-color="#FB7185"/>
      <stop offset="100%" stop-color="#FDA4AF"/>
    </linearGradient>
    <linearGradient id="txtGradH3" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="70%" stop-color="#F1F5F9"/>
      <stop offset="100%" stop-color="#CBD5E1"/>
    </linearGradient>
    <filter id="cleanDropH" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="-5" dy="8" stdDeviation="12" flood-color="#030508" flood-opacity="0.6"/>
    </filter>
  </defs>

  <rect width="1260" height="420" fill="url(#bgH3)"/>

  <!-- EMBLEM on the Left -->
  <g transform="translate(60, 30) scale(0.72)">
    <!-- Base Bubble -->
    <path d="M 175 130 C 270 130, 360 160, 360 245 C 360 295, 320 338, 255 348 C 220 354, 180 348, 145 330 L 105 348 C 98 351, 90 344, 93 336 L 106 302 C 96 285, 90 265, 90 245 C 90 165, 130 130, 175 130 Z"
          fill="url(#vGradH3)"/>
    <!-- Foreground Bubble -->
    <path d="M 325 190 C 390 190, 420 232, 420 280 C 420 345, 360 385, 290 385 C 268 385, 248 379, 232 370 L 195 388 C 187 392, 178 385, 182 376 L 191 350 C 176 333, 168 310, 168 280 C 168 222, 230 190, 325 190 Z"
          fill="url(#cGradH3)"
          filter="url(#cleanDropH)"/>
    <!-- Precision Lightning Bolt -->
    <path d="M 292 236 L 272 274 L 298 274 L 262 331 L 274 288 L 250 288 Z"
          fill="#FFFFFF"
          opacity="0.98"/>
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
          fill="url(#txtGradH3)">Push<tspan fill="#6366F1">DM</tspan></text>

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
with open(f'{output_dir}/pushdm-icon-final.svg', 'w') as f:
    f.write(svg_master_clean)

with open(f'{output_dir}/pushdm-meta-app-icon.svg', 'w') as f:
    f.write(svg_square_full)

with open(f'{output_dir}/pushdm-lockup-final.svg', 'w') as f:
    f.write(svg_lockup_v3)

cairosvg.svg2png(bytestring=svg_master_clean.encode(), write_to=f'{output_dir}/pushdm-icon-final.png', output_width=1024, output_height=1024)
cairosvg.svg2png(bytestring=svg_square_full.encode(), write_to=f'{output_dir}/pushdm-meta-app-icon-1024.png', output_width=1024, output_height=1024)
cairosvg.svg2png(bytestring=svg_lockup_v3.encode(), write_to=f'{output_dir}/pushdm-lockup-final.png', output_width=2520, output_height=840)

print('V3 Final Perfection generated successfully!')
