import re

path = '/opt/data/work/pushchat/landing.html'
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

# Tambahkan CSS adaptif theme untuk simulasi mockup di landing.html
mockup_css = """
        /* Interactive Phone Mockup Theme Variables */
        :root {
            --mockup-phone-border: #E4E4E7;
            --mockup-phone-bg: #FFFFFF;
            --mockup-screen-bg: #FAFAFA;
            --mockup-screen-border: #E4E4E7;
            --mockup-top-bar-bg: #F4F4F5;
            --mockup-top-bar-border: #E4E4E7;
            --mockup-top-bar-text: #71717A;
            --mockup-card-bg: #FFFFFF;
            --mockup-card-border: #E4E4E7;
            --mockup-text-main: #09090B;
            --mockup-text-sub: #71717A;
            --mockup-comment-bg: #F4F4F5;
            --mockup-comment-border: #09090B;
            --mockup-comment-text: #27272A;
            --mockup-bot-badge-bg: #09090B;
            --mockup-bot-badge-text: #FFFFFF;
            --mockup-dm-bg: #FFFFFF;
            --mockup-dm-border: #E4E4E7;
            --mockup-dm-bubble-bg: #09090B;
            --mockup-dm-bubble-border: #09090B;
            --mockup-dm-bubble-text: #FFFFFF;
            --mockup-dm-btn-bg: #FFFFFF;
            --mockup-dm-btn-text: #09090B;
            --mockup-dm-btn-border: #E4E4E7;
            --mockup-verified-text: #52525B;
            --mockup-home-bar: #D4D4D8;
        }

        [data-theme="dark"] {
            --mockup-phone-border: #27272A;
            --mockup-phone-bg: #09090B;
            --mockup-screen-bg: #09090B;
            --mockup-screen-border: #27272A;
            --mockup-top-bar-bg: #111113;
            --mockup-top-bar-border: #1F1F23;
            --mockup-top-bar-text: #A1A1AA;
            --mockup-card-bg: #141417;
            --mockup-card-border: #27272A;
            --mockup-text-main: #F4F4F5;
            --mockup-text-sub: #D4D4D8;
            --mockup-comment-bg: #18181B;
            --mockup-comment-border: #FFFFFF;
            --mockup-comment-text: #E4E4E7;
            --mockup-bot-badge-bg: #27272A;
            --mockup-bot-badge-text: #10B981;
            --mockup-dm-bg: #121215;
            --mockup-dm-border: #27272A;
            --mockup-dm-bubble-bg: #18181B;
            --mockup-dm-bubble-border: #27272A;
            --mockup-dm-bubble-text: #FFFFFF;
            --mockup-dm-btn-bg: #FFFFFF;
            --mockup-dm-btn-text: #000000;
            --mockup-dm-btn-border: #FFFFFF;
            --mockup-verified-text: #93C5FD;
            --mockup-home-bar: #3F3F46;
        }

        .phone-mockup-wrap {
            position: relative;
            background: var(--mockup-phone-bg);
            border: 1px solid var(--mockup-phone-border);
            border-radius: 36px;
            padding: 12px;
            box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.08);
            transition: all 0.2s ease;
        }

        .phone-island-bar {
            width: 70px;
            height: 14px;
            background: var(--mockup-card-border);
            border-radius: 20px;
            margin: 0 auto 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 6px;
        }

        .island-lens {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: var(--mockup-top-bar-text);
        }

        .island-dot {
            width: 3px;
            height: 3px;
            border-radius: 50%;
            background: var(--mockup-top-bar-text);
        }

        .phone-mockup-screen {
            background: var(--mockup-screen-bg);
            border: 1px solid var(--mockup-screen-border);
            border-radius: 24px;
            overflow: hidden;
            display: flex;
            flex-direction: column;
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
            color: var(--text-main);
            font-weight: 600;
            background: rgba(0, 0, 0, 0.06);
            padding: 1px 5px;
            border-radius: 4px;
            border: 1px solid var(--border-subtle);
        }

        [data-theme="dark"] .ig-tag-keyword {
            background: rgba(255, 255, 255, 0.1);
            color: #FFFFFF;
        }

        /* Comment Section */
        .ig-comment-thread {
            background: var(--mockup-comment-bg);
            border-left: 2px solid var(--mockup-comment-border);
            padding: 8px 10px;
            border-radius: 0 8px 8px 0;
            margin-top: 6px;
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
            gap: 5px;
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
            color: var(--mockup-top-bar-text);
            display: flex;
            align-items: center;
            gap: 5px;
        }

        .ig-dm-speed {
            font-size: 10px;
            font-family: var(--font-mono);
            color: var(--mockup-bot-badge-text);
            background: var(--mockup-bot-badge-bg);
            padding: 2px 6px;
            border-radius: 4px;
            font-weight: 600;
        }

        .ig-dm-bubble {
            background: var(--mockup-dm-bubble-bg);
            border: 1px solid var(--mockup-dm-bubble-border);
            border-radius: 14px 14px 14px 3px;
            padding: 10px 12px;
            color: var(--mockup-dm-bubble-text);
            font-size: 12px;
            line-height: 1.45;
        }

        .ig-dm-card-action {
            margin-top: 8px;
            background: var(--mockup-dm-btn-bg);
            color: var(--mockup-dm-btn-text);
            border: 1px solid var(--mockup-dm-btn-border);
            font-size: 12px;
            font-weight: 600;
            text-align: center;
            padding: 7px 10px;
            border-radius: 8px;
            display: block;
            text-decoration: none;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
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
            height: 4px;
            background: var(--mockup-home-bar);
            border-radius: 2px;
            margin: 16px auto 4px;
        }
"""

# Ganti blok CSS lama
old_css_pattern = re.compile(r'\.phone-mockup-wrap\s*\{.*?\.screen-bottom-bar\s*\{.*?\}', re.DOTALL)
if old_css_pattern.search(html):
    html = old_css_pattern.sub(mockup_css.strip(), html)
    print("Replaced mockup CSS via regex")
else:
    # Jika tidak cocok persis, replace manual target blok
    print("Regex didn't match, checking manually")

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)
print("Saved landing.html")
