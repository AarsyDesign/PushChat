import re

path = '/opt/data/work/pushchat/landing.html'
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update :root to Light Mode variables and add [data-theme="dark"]
light_root_css = """        :root {
            --bg-canvas: #ffffff;
            --bg-surface: #f8fafc;
            --bg-surface-elevated: #ffffff;
            --border-subtle: #e2e8f0;
            --border-hover: #cbd5e1;
            --text-main: #09090b;
            --text-muted: #64748b;
            --text-subtle: #94a3b8;
            --brand-primary: #09090b;
            --brand-primary-hover: #27272a;
            --font-sans: 'Geist', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            --font-mono: 'Geist Mono', monospace;
        }

        [data-theme="dark"] {
            --bg-canvas: #000000;
            --bg-surface: #0a0a0a;
            --bg-surface-elevated: #111111;
            --border-subtle: #222222;
            --border-hover: #333333;
            --text-main: #ededed;
            --text-muted: #888888;
            --text-subtle: #555555;
            --brand-primary: #ffffff;
            --brand-primary-hover: #e0e0e0;
        }"""

# Replace :root block
old_root = re.search(r'        :root \{[^}]+\}', html, re.DOTALL).group(0)
html = html.replace(old_root, light_root_css)

# Update hardcoded dark values in landing.html
html = html.replace('background: rgba(0, 0, 0, 0.85);', 'background: var(--bg-canvas);')
html = html.replace('background: #141414;\n            border: 1px solid #2a2a2a;\n            padding: 2px 7px;\n            border-radius: 4px;\n            color: #888888;', 'background: var(--bg-surface);\n            border: 1px solid var(--border-subtle);\n            padding: 2px 7px;\n            border-radius: 4px;\n            color: var(--text-muted);')
html = html.replace('background: #ffffff;\n            color: #000000;', 'background: var(--brand-primary);\n            color: var(--bg-canvas);')
html = html.replace('background: #030303;', 'background: var(--bg-surface);')
html = html.replace('background: #080808;', 'background: var(--bg-surface);')
html = html.replace('color: #a1a1aa;', 'color: var(--text-muted);')

# Add Theme Toggle Button to nav-actions in header
theme_btn_html = """                <button id="theme-toggle-btn" onclick="toggleTheme()" class="btn-text" style="display:inline-flex; align-items:center; justify-content:center; width:36px; height:36px; padding:0; border-radius:6px; border:1px solid var(--border-subtle); background:transparent; cursor:pointer;" title="Toggle Light/Dark Theme">
                    <svg id="theme-icon-sun" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:none;"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
                    <svg id="theme-icon-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
                </button>
                <a href="/login" class="btn-text">Log in</a>"""

html = html.replace('<a href="/login" class="btn-text">Log in</a>', theme_btn_html, 1)

# Add JS theme script before </body>
theme_script = """    <script>
        function initTheme() {
            const saved = localStorage.getItem('pushchat_theme') || 'light';
            setTheme(saved);
        }
        function setTheme(t) {
            document.documentElement.setAttribute('data-theme', t);
            localStorage.setItem('pushchat_theme', t);
            const sun = document.getElementById('theme-icon-sun');
            const moon = document.getElementById('theme-icon-moon');
            if (sun && moon) {
                if (t === 'dark') {
                    sun.style.display = 'block';
                    moon.style.display = 'none';
                } else {
                    sun.style.display = 'none';
                    moon.style.display = 'block';
                }
            }
        }
        function toggleTheme() {
            const cur = document.documentElement.getAttribute('data-theme') || 'light';
            setTheme(cur === 'dark' ? 'light' : 'dark');
        }
        initTheme();
    </script>
</body>"""

html = html.replace('</body>', theme_script)

# Make default html tag light
html = html.replace('<!DOCTYPE html>\n<html lang="en">', '<!DOCTYPE html>\n<html lang="en" data-theme="light">')

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)

print("landing.html updated with Light Mode default and theme toggle!")
