import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/antislop'
os.makedirs(out_dir, exist_ok=True)

# ==============================================================================
# ANTI-SLOP AUDIT & IDENTITY CRAFT:
# 
# Mengapa desain sebelumnya slop:
# 1. Menumpuk tren AI: Squircle hitam + glow radial ungu-oranye + drop shadow tebal + glassmorphism.
# 2. Cliché visual: Pesawat kertas / petir / dots yang dipaksakan masuk bersamaan ke dalam balon chat.
# 3. Terlalu banyak detail mikro yang membuat bentuk dasarnya tidak terbaca sekilas.
#
# Arah Anti-Slop Murni (Dials: ENERGY 1, RHYTHM 1, MOTION 1 - Swiss Precision):
# - Bentuk: SATU siluet balon percakapan monolitik murni.
# - Karakter: Huruf 'P' terukir langsung di ekor dan tubuh balon chat (The Push Monogram).
# - Tanpa ornamen palsu: Tidak ada petir, tidak ada pesawat, tidak ada titik, tidak ada glow berlebihan.
# - Geometri: Kurva Bézier kontinu yang sangat presisi, solid, tebal, dan bernilai abadi.
# - Warna: Solid Deep Obsidian Black background + Electric Cobalt/Ultramarine Gradient murni (2 warna saja).
# ==============================================================================

svg_pure_monogram = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <!-- Background Canvas: Clean Matte Dark Slate, no cheesy radial glow orbs -->
    <rect id="bg_canvas" width="512" height="512" fill="#090A0F"/>

    <!-- Exact 2-Color Functional Gradient: Indigo Blue to Pure Cobalt -->
    <linearGradient id="pureCobalt" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4F46E5"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
  </defs>

  <!-- Clean Base Tile (Subtle 1px border, no blur slop) -->
  <rect width="512" height="512" rx="112" fill="#090A0F"/>
  <rect width="508" height="508" x="2" y="2" rx="110" fill="none" stroke="#1E2330" stroke-width="2"/>

  <!-- THE PUSHDM ICON: "The Monolithic P-Chat" -->
  <!-- Monogram huruf 'P' yang batang vertikalnya kokoh, dan loop kepalanya adalah balon chat ber-ekor presisi -->
  <g transform="translate(4, 0)">
    <!-- Main Solid Silhouette of 'P' + Chat Bubble -->
    <path d="M 148 116
             L 288 116
             C 368 116, 424 168, 424 240
             C 424 312, 368 364, 288 364
             L 220 364
             L 172 404
             C 164 411, 152 405, 152 395
             L 152 364
             L 148 364
             C 126 364, 108 346, 108 324
             L 108 156
             C 108 134, 126 116, 148 116 Z"
          fill="url(#pureCobalt)"/>

    <!-- Inner Window forming the Counter of 'P' (Negative Space) -->
    <!-- Bentuk jendela pesan minimalis dan proporsional -->
    <path d="M 194 186
             L 278 186
             C 316 186, 344 210, 344 240
             C 344 270, 316 294, 278 294
             L 194 294
             C 183 294, 174 285, 174 274
             L 174 206
             C 174 195, 183 186, 194 186 Z"
          fill="#090A0F"/>
  </g>
</svg>'''

# Versi Horizontal Lockup Minimalis Anti-Slop
svg_pure_lockup = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 380" width="1200" height="380">
  <defs>
    <linearGradient id="lockupCobalt" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4F46E5"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
  </defs>

  <rect width="1200" height="380" fill="#090A0F"/>

  <!-- Left Emblem -->
  <g transform="translate(60, 40) scale(0.6)">
    <path d="M 148 116 L 288 116 C 368 116, 424 168, 424 240 C 424 312, 368 364, 288 364 L 220 364 L 172 404 C 164 411, 152 405, 152 395 L 152 364 L 148 364 C 126 364, 108 346, 108 324 L 108 156 C 108 134, 126 116, 148 116 Z"
          fill="url(#lockupCobalt)"/>
    <path d="M 194 186 L 278 186 C 316 186, 344 210, 344 240 C 344 270, 316 294, 278 294 L 194 294 C 183 294, 174 285, 174 274 L 174 206 C 174 195, 183 186, 194 186 Z"
          fill="#090A0F"/>
  </g>

  <!-- Clean Vertical Hairline -->
  <line x1="380" y1="110" x2="380" y2="270" stroke="#1E2330" stroke-width="2"/>

  <!-- Clean Wordmark (No monospaced slop, no cheesy tracking) -->
  <g transform="translate(430, 0)">
    <text x="0" y="200" 
          font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" 
          font-size="88" 
          font-weight="700" 
          letter-spacing="-1.5" 
          fill="#FFFFFF">Push<tspan fill="#3B82F6">DM</tspan></text>
    
    <text x="4" y="248" 
          font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" 
          font-size="16" 
          font-weight="500" 
          letter-spacing="4" 
          fill="#64748B">META COMMENT-TO-DM AUTOMATION</text>
  </g>
</svg>'''

# Save clean files
svg_icon_path = f'{out_dir}/pushdm-antislop-icon.svg'
svg_lockup_path = f'{out_dir}/pushdm-antislop-lockup.svg'
with open(svg_icon_path, 'w') as f:
    f.write(svg_pure_monogram)
with open(svg_lockup_path, 'w') as f:
    f.write(svg_pure_lockup)

png_icon_path = f'{out_dir}/pushdm-antislop-icon-1024.png'
png_lockup_path = f'{out_dir}/pushdm-antislop-lockup-2400.png'
cairosvg.svg2png(bytestring=svg_pure_monogram.encode(), write_to=png_icon_path, output_width=1024, output_height=1024)
cairosvg.svg2png(bytestring=svg_pure_lockup.encode(), write_to=png_lockup_path, output_width=2400, output_height=760)

print('Anti-slop clean logo generated!')
