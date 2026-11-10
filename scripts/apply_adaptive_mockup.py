import re

path = '/opt/data/work/pushchat/landing.html'
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

# Ambil blok dari .hardware-container sampai .screen-bottom-bar
start_idx = html.find('/* Mockup Hardware Frame */')
end_str = '.screen-bottom-bar {'
end_idx = html.find(end_str)
end_closing = html.find('}', end_idx) + 1

old_block = html[start_idx:end_closing]
print("Found old block:", len(old_block), "chars")

new_block = """/* Mockup Hardware Frame (Adaptive Full Light / Full Dark) */
        :root {
            --mockup-frame-bg: #FFFFFF;
            --mockup-frame-border: #E4E4E7;
            --mockup-frame-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.08);
            --mockup-island-bg: #F4F4F5;
            --mockup-island-border: #E4E4E7;
            --mockup-lens-bg: #D4D4D8;
            --mockup-dot-bg: #A1A1AA;
            
            --mockup-screen-bg: #FAFAFA;
            --mockup-screen-border: #E4E4E7;
            --mockup-screen-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
            
            --mockup-top-bar-bg: #FFFFFF;
            --mockup-top-bar-border: #E4E4E7;
            --mockup-top-bar-text: #71717A;
            
            --mockup-card-bg: #FFFFFF;
            --mockup-card-border: #E4E4E7;
            --mockup-text-main: #09090B;
            --mockup-text-sub: #52525B;
            --mockup-tag-bg: #F4F4F5;
            --mockup-tag-text: #09090B;
            
            --mockup-comment-bg: #F4F4F5;
            --mockup-comment-border: #09090B;
            --mockup-comment-text: #27272A;
            --mockup-bot-badge-bg: #09090B;
            --mockup-bot-badge-text: #FFFFFF;
            
            --mockup-dm-bg: #FFFFFF;
            --mockup-dm-border: #E4E4E7;
            --mockup-dm-title: #71717A;
            --mockup-speed-bg: #F4F4F5;
            --mockup-speed-text: #09090B;
            
            --mockup-bubble-bg: #09090B;
            --mockup-bubble-border: #09090B;
            --mockup-bubble-text: #FFFFFF;
            --mockup-btn-bg: #FFFFFF;
            --mockup-btn-text: #09090B;
            --mockup-btn-border: #E4E4E7;
            --mockup-verified-text: #71717A;
            --mockup-home-bar: #D4D4D8;
        }

        [data-theme="dark"] {
            --mockup-frame-bg: #0A0A0A;
            --mockup-frame-border: #222222;
            --mockup-frame-shadow: 0 20px 40px rgba(0, 0, 0, 0.8), inset 0 1px 0 rgba(255, 255, 255, 0.08);
            --mockup-island-bg: #000000;
            --mockup-island-border: #1A1A1A;
            --mockup-lens-bg: #09090B;
            --mockup-dot-bg: #18181B;
            
            --mockup-screen-bg: #09090B;
            --mockup-screen-border: #27272A;
            --mockup-screen-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
            
            --mockup-top-bar-bg: #111113;
            --mockup-top-bar-border: #1F1F23;
            --mockup-top-bar-text: #A1A1AA;
            
            --mockup-card-bg: #141417;
            --mockup-card-border: #27272A;
            --mockup-text-main: #F4F4F5;
            --mockup-text-sub: #D4D4D8;
            --mockup-tag-bg: rgba(255, 255, 255, 0.1);
            --mockup-tag-text: #FFFFFF;
            
            --mockup-comment-bg: #18181B;
            --mockup-comment-border: #FFFFFF;
            --mockup-comment-text: #E4E4E7;
            --mockup-bot-badge-bg: #27272A;
            --mockup-bot-badge-text: #10B981;
            
            --mockup-dm-bg: #121215;
            --mockup-dm-border: #27272A;
            --mockup-dm-title: #A1A1AA;
            --mockup-speed-bg: rgba(16, 185, 129, 0.15);
            --mockup-speed-text: #10B981;
            
            --mockup-bubble-bg: #18181B;
            --mockup-bubble-border: #27272A;
            --mockup-bubble-text: #FFFFFF;
            --mockup-btn-bg: #FFFFFF;
            --mockup-btn-text: #000000;
            --mockup-btn-border: #FFFFFF;
            --mockup-verified-text: #93C5FD;
            --mockup-home-bar: #3F3F46;
        }

        .hardware-container {
            position: relative;
        }

        .titanium-frame {
            background: var(--mockup-frame-bg);
            border: 1px solid var(--mockup-frame-border);
            border-radius: 28px;
            padding: 16px;
            box-shadow: var(--mockup-frame-shadow);
            position: relative;
            transition: all 0.2s ease;
        }

        .titanium-island {
            width: 80px;
            height: 16px;
            background: var(--mockup-island-bg);
            border: 1px solid var(--mockup-island-border);
            border-radius: 10px;
            margin: 0 auto 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }

        .island-lens {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: var(--mockup-lens-bg);
            border: 1px solid var(--mockup-island-border);
        }

        .island-dot {
            width: 4px;
            height: 4px;
            border-radius: 50%;
            background: var(--mockup-dot-bg);
        }

        .phone-mockup-screen {
            background: var(--mockup-screen-bg);
            border: 1px solid var(--mockup-screen-border);
            border-radius: 18px;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            box-shadow: var(--mockup-screen-shadow);
            transition: all 0.2s ease;
        }

        .phone-top-bar {
            background: var(--mockup-top-bar-bg);
            padding: 8px 12px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 11px;
            font-weight: 600;
            color: var(--mockup-top-bar-text);
            border-bottom: 1px solid var(--mockup-top-bar-border);
        }

        .phone-content {
            padding: 12px;
            display: flex;
            flex-direction: column;
            gap: 12px;
            font-family: var(--font-sans);
        }

        /* Post Card Header */
        .ig-post-card {
            background: var(--mockup-card-bg);
            border: 1px solid var(--mockup-card-border);
            border-radius: 12px;
            padding: 10px;
            transition: all 0.2s ease;
        }

        .ig-user-row {
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 6px;
        }

        .ig-avatar {
            width: 24px;
            height: 24px;
            border-radius: 50%;
            background: linear-gradient(45deg, #f09433 0%, #e6683c 25%, #dc2743 50%, #cc2366 75%, #bc1888 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 10px;
            font-weight: 700;
            color: #ffffff;
        }

        .ig-username {
            font-size: 12px;
            font-weight: 600;
            color: var(--mockup-text-main);
        }

        .ig-caption {
            font-size: 12px;
            color: var(--mockup-text-sub);
            line-height: 1.4;
        }

        .ig-tag-keyword {
            color: var(--mockup-tag-text);
            font-weight: 600;
            background: var(--mockup-tag-bg);
            padding: 1px 5px;
            border-radius: 4px;
            border: 1px solid var(--mockup-card-border);
        }

        /* Comment Section */
        .ig-comment-thread {
            background: var(--mockup-comment-bg);
            border-left: 2px solid var(--mockup-comment-border);
            padding: 8px 10px;
            border-radius: 0 8px 8px 0;
            margin-top: 6px;
            transition: all 0.2s ease;
        }

        .ig-comment-row {
            display: flex;
            align-items: flex-start;
            gap: 8px;
            font-size: 11.5px;
        }

        .ig-comment-text {
            color: var(--mockup-comment-text);
        }

        .ig-comment-text strong {
            color: var(--mockup-text-main);
        }

        .ig-bot-reply {
            margin-top: 6px;
            margin-left: 18px;
            font-size: 11px;
            color: var(--mockup-text-sub);
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .ig-bot-badge {
            background: var(--mockup-bot-badge-bg);
            color: var(--mockup-bot-badge-text);
            padding: 1px 6px;
            border-radius: 4px;
            font-size: 9.5px;
            font-weight: 600;
        }

        /* Direct Message Bubble */
        .ig-dm-container {
            background: var(--mockup-dm-bg);
            border: 1px solid var(--mockup-dm-border);
            border-radius: 12px;
            padding: 12px;
            margin-top: 2px;
            transition: all 0.2s ease;
        }

        .ig-dm-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 8px;
            padding-bottom: 6px;
            border-bottom: 1px solid var(--mockup-dm-border);
        }

        .ig-dm-title {
            font-size: 11px;
            font-weight: 600;
            color: var(--mockup-dm-title);
            display: flex;
            align-items: center;
            gap: 5px;
        }

        .ig-dm-speed {
            font-size: 10px;
            font-family: var(--font-mono);
            color: var(--mockup-speed-text);
            background: var(--mockup-speed-bg);
            padding: 2px 6px;
            border-radius: 4px;
            font-weight: 600;
        }

        .ig-dm-bubble {
            background: var(--mockup-bubble-bg);
            border: 1px solid var(--mockup-bubble-border);
            border-radius: 14px 14px 14px 3px;
            padding: 10px 12px;
            color: var(--mockup-bubble-text);
            font-size: 12px;
            line-height: 1.45;
        }

        .ig-dm-card-action {
            margin-top: 8px;
            background: var(--mockup-btn-bg);
            color: var(--mockup-btn-text);
            border: 1px solid var(--mockup-btn-border);
            font-size: 12px;
            font-weight: 600;
            text-align: center;
            padding: 7px 10px;
            border-radius: 8px;
            display: block;
            text-decoration: none;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
        }

        .ig-verified-pill {
            margin-top: 6px;
            display: flex;
            align-items: center;
            gap: 4px;
            font-size: 10.5px;
            color: var(--mockup-verified-text);
        }

        .screen-bottom-bar {
            width: 90px;
            height: 3px;
            background: var(--mockup-home-bar);
            border-radius: 2px;
            margin: 16px auto 4px;
        }"""

html = html[:start_idx] + new_block + html[end_closing:]
with open(path, 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated landing.html with adaptive mockup styles!")
