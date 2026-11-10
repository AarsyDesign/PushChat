import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/real_evolution'
os.makedirs(out_dir, exist_ok=True)

# Inti Logo Asli PushNotif:
# <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
# <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
# <rect x="172" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>

# Sekarang untuk PushDM:
# Basisnya TETAP HURUF "P" ASLI PUSHNOTIF YANG KAPTEN SUKA ITU!
# Kita hanya memberi sentuhan DM yang sangat presisi & berkelas, BUKAN mengubah bentuk P-nya jadi aneh atau kartun!

# ==============================================================================
# VARIAN A: "The Native PushDM Mark"
# Huruf 'P' 100% PERSIS PushNotif.
# Badge mengambang di kanan atas diberi ekor chat micro (speech bubble badge)
# ==============================================================================
var_a = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Identical PushNotif 'P' -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
  <!-- Floating Chat Badge: Squircle dengan pointer kecil ke bawah kiri -->
  <path d="M 172 44 
           H 210 
           C 217.7 44, 224 50.3, 224 58 
           V 72 
           C 224 79.7, 217.7 86, 210 86 
           H 188 
           L 174 96 
           C 170.5 98.5, 166 96, 166 91.5 
           V 86 
           H 172 
           C 164.3 86, 158 79.7, 158 72 
           V 58 
           C 158 50.3, 164.3 44, 172 44 Z" 
        fill="#FFFFFF" 
        stroke="#111111" 
        stroke-width="10" 
        stroke-linejoin="round"/>
</svg>'''

# ==============================================================================
# VARIAN B: "The Counter Pointer"
# Huruf 'P' 100% siluet luar PushNotif + Badge kotak asli 100% PushNotif.
# Perbedaan HANYA di rongga dalam (counter): diberi ekor kecil ke kiri bawah
# sehingga lubang dalam huruf P berwujud balon dialog halus.
# ==============================================================================
var_b = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Identical PushNotif 'P' with chat-tail in the counter -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V116L95 125C93 127 95 130 98 130H142C148.627 130 154 124.627 154 118V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
  <!-- Original PushNotif Badge -->
  <rect x="172" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

# ==============================================================================
# VARIAN C: "The Twin Monolith"
# Dua huruf monolitik: 'P' dan 'D' tebal berdampingan di dalam tile hitam yang sama
# Huruf 'D' memiliki ekor chat di bawahnya.
# ==============================================================================
var_c = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Stem P -->
  <rect x="52" y="66" width="34" height="124" rx="17" fill="#FFFFFF"/>
  <!-- Chat Bubble as 'D' / loop P -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M 98 66 H 154 C 178 66 196 84 196 108 C 196 132 178 150 154 150 H 126 L 108 168 C 104 172 98 169 98 164 V 66 Z M 132 96 H 150 C 158 96 164 102 164 108 C 164 114 158 120 150 120 H 132 V 96 Z" fill="#FFFFFF"/>
</svg>'''

for name, s in [('var_a', var_a), ('var_b', var_b), ('var_c', var_c)]:
    cairosvg.svg2png(bytestring=s.encode(), write_to=f'{out_dir}/{name}.png', output_width=512, output_height=512)

# Buat Side-by-Side dengan PushNotif ASLI
with open('/opt/data/work/pushnotif/static/brand/logo-mark.svg') as f:
    pn_orig = f.read()

cmp_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 500" width="1080" height="500" fill="#0C0D12">
  <rect width="1080" height="500" fill="#0C0D12"/>

  <!-- Judul -->
  <text x="50" y="55" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="22" font-weight="800" fill="#FFFFFF">PushNotif vs PushDM (Sister Brand Identity)</text>
  <text x="50" y="85" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="14" font-weight="500" fill="#71717A">Mempertahankan siluet huruf P asli PushNotif, tanpa elemen aneh / kartun.</text>

  <!-- Kolom 0: PushNotif Asli (Benchmark) -->
  <g transform="translate(50, 120)">
    <rect width="210" height="320" rx="16" fill="#16171E" stroke="#262730" stroke-width="1"/>
    <g transform="translate(25, 25) scale(0.625)">
      {pn_orig}
    </g>
    <text x="105" y="225" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="16" font-weight="800" fill="#FFFFFF">PushNotif</text>
    <text x="105" y="250" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12" font-weight="500" fill="#71717A">Produk Utama (Kakak)</text>
    <text x="105" y="280" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="700" fill="#10B981">SSoT Benchmark</text>
  </g>

  <!-- Kolom 1: PushDM Opsi A -->
  <g transform="translate(300, 120)">
    <rect width="230" height="320" rx="16" fill="#16171E" stroke="#3B82F6" stroke-width="1.5"/>
    <g transform="translate(35, 25) scale(0.625)">
      {var_a}
    </g>
    <text x="115" y="225" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="16" font-weight="800" fill="#FFFFFF">PushDM (Opsi A)</text>
    <text x="115" y="250" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12" font-weight="600" fill="#3B82F6">P Asli + Badge Chat</text>
    <text x="115" y="280" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">Huruf P 100% sama persis,</text>
    <text x="115" y="298" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">badge diganti balon chat.</text>
  </g>

  <!-- Kolom 2: PushDM Opsi B -->
  <g transform="translate(560, 120)">
    <rect width="230" height="320" rx="16" fill="#16171E" stroke="#262730" stroke-width="1"/>
    <g transform="translate(35, 25) scale(0.625)">
      {var_b}
    </g>
    <text x="115" y="225" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="16" font-weight="800" fill="#FFFFFF">PushDM (Opsi B)</text>
    <text x="115" y="250" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12" font-weight="600" fill="#F59E0B">P Asli + Lubang Chat</text>
    <text x="115" y="280" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">Siluet luar 100% sama,</text>
    <text x="115" y="298" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">rongga dalam berwujud chat.</text>
  </g>

  <!-- Kolom 3: PushDM Opsi C -->
  <g transform="translate(820, 120)">
    <rect width="230" height="320" rx="16" fill="#16171E" stroke="#262730" stroke-width="1"/>
    <g transform="translate(35, 25) scale(0.625)">
      {var_c}
    </g>
    <text x="115" y="225" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="16" font-weight="800" fill="#FFFFFF">PushDM (Opsi C)</text>
    <text x="115" y="250" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12" font-weight="600" fill="#8B5CF6">Monogram P &amp; D</text>
    <text x="115" y="280" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">Tiang P + Balon huruf D,</text>
    <text x="115" y="298" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="400" fill="#A1A1AA">bold dan monolitik.</text>
  </g>
</svg>'''

cairosvg.svg2png(bytestring=cmp_svg.encode(), write_to=f'{out_dir}/comparison.png', output_width=1080, output_height=500)
print('Evolution done!')
