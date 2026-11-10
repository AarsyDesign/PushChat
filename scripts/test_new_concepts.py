import cairosvg
import os

out_dir = '/opt/data/work/pushchat/static/brand/fresh_concepts'
os.makedirs(out_dir, exist_ok=True)

# 1. Konsep A: The Kinetic Send Bubble (Squircle Bubble + Negative Space Send Arrow 45° + floating dot)
# Viewbox: 0 0 256 256
konsep_a_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="512" height="512" fill="none">
  <rect x="8" y="8" width="240" height="240" rx="58" fill="#111111"/>
  <!-- Squircle Chat Bubble Body -->
  <path fill-rule="evenodd" clip-rule="evenodd" d="
    M60 64
    C60 52.9543 68.9543 44 80 44
    H176
    C187.046 44 196 52.9543 196 64
    V148
    C196 159.046 187.046 168 176 168
    H110
    L72 198
    C66.5 202.5 58 198.5 58 191
    V168
    H60
    C60 168 60 168 60 168
    V64
    Z
    M128 78
    L164 114
    L134 114
    L134 146
    L122 146
    L122 114
    L92 114
    L128 78
    Z
  " fill="#FFFFFF"/>
</svg>'''

cairosvg.svg2png(bytestring=konsep_a_svg.encode('utf-8'), write_to=f"{out_dir}/test_a.png")
print("Concept A written")
