import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/perfect_sister'
os.makedirs(out_dir, exist_ok=True)

# 1. Official PushNotif exact SVG (Standar Emas)
pushnotif_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
  <rect x="172" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

# 2. PushDM - Konsep 1: Chat Bubble Badge (Paling Presisi & Bersih)
# Di pojok kanan atas, badge persegi diganti speech bubble proporsional dengan ekor lembut ke arah huruf P
# Menggunakan stroke="#111111" stroke-width="10" persis seperti PushNotif
pushdm_chat_badge = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Huruf P Asli 100% -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
  <!-- Balon Obrolan Badge: Geometri Murni, Ekor Menghadap P, Celah 10px Hitam Rapi -->
  <path d="M 174 44 
           H 200 
           C 208.8 44 216 51.2 216 60 
           V 68 
           C 216 76.8 208.8 84 200 84 
           H 186 
           L 174 94 
           C 171.5 96 168 94.2 168 91 
           V 84 
           H 174 
           C 165.2 84 158 76.8 158 68 
           V 60 
           C 158 51.2 165.2 44 174 44 Z" 
        fill="#FFFFFF" 
        stroke="#111111" 
        stroke-width="10" 
        stroke-linejoin="round" 
        stroke-linecap="round"/>
</svg>'''

# 3. PushDM - Konsep 2: Paper Plane / Direct Message Send Icon Badge
# Badge di kanan atas berupa ikon kirim pesan langsung (DM Send)
pushdm_send_badge = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V128H142C148.627 128 154 122.627 154 116V104C154 97.3726 148.627 92 142 92H104Z" fill="#FFFFFF"/>
  <!-- Paper Plane DM Badge di pojok kanan atas dengan Celah 10px -->
  <path d="M 218 42 
           L 160 66 
           C 156.5 67.5 156.5 72.5 160 74 
           L 182 82 
           L 190 104 
           C 191.5 107.5 196.5 107.5 198 104 
           L 222 46 
           C 223 43.5 220.5 41 218 42 Z" 
        fill="#FFFFFF" 
        stroke="#111111" 
        stroke-width="10" 
        stroke-linejoin="round" 
        stroke-linecap="round"/>
</svg>'''

# 4. PushDM - Konsep 3: Monogram P yang Rongga Dalamnya Berupa Chat Bubble
# Lubang dalam huruf P diberi ekor chat, sementara badge kanan atas tetap badge kotak asli
pushdm_chat_counter = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Huruf P dengan rongga dalam chat bubble -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="M64 76C64 64.9543 72.9543 56 84 56H148C172.301 56 192 75.6995 192 100V120C192 144.301 172.301 164 148 164H104V188C104 199.046 95.0457 208 84 208C72.9543 208 64 199.046 64 188V76ZM104 92V114 L 96 122 C 94.5 123.5 95.5 126 97.5 126 H 142 C 148.627 126 154 120.627 154 114 V 104 C 154 97.3726 148.627 92 142 92 H 104 Z" fill="#FFFFFF"/>
  <rect x="172" y="44" width="38" height="38" rx="14" fill="#FFFFFF" stroke="#111111" stroke-width="10"/>
</svg>'''

# Render masing-masing ikon secara independen ke PNG resolusi tinggi
cairosvg.svg2png(bytestring=pushdm_chat_badge.encode(), write_to=f'{out_dir}/pushdm-chat-badge.png', output_width=512, output_height=512)
cairosvg.svg2png(bytestring=pushdm_send_badge.encode(), write_to=f'{out_dir}/pushdm-send-badge.png', output_width=512, output_height=512)
cairosvg.svg2png(bytestring=pushdm_chat_counter.encode(), write_to=f'{out_dir}/pushdm-chat-counter.png', output_width=512, output_height=512)

# Simpan SVG resmi
with open(f'{out_dir}/pushdm-chat-badge.svg', 'w') as f:
    f.write(pushdm_chat_badge)

print("Standalone icons generated!")
