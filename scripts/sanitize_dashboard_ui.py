import re

path = '/opt/data/work/pushchat/static/dashboard.html'
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update metric values in Dashboard View
html = html.replace('<div class="metric-value" id="stat-total-dm">2,310</div>', '<div class="metric-value" id="stat-total-dm">0</div>')
html = html.replace('<div class="metric-value">1,842</div>\n                        <div class="metric-sub">79.7% CTR on CTA Buttons</div>', '<div class="metric-value">0</div>\n                        <div class="metric-sub">0% CTR on CTA Buttons</div>')
html = html.replace('<div class="metric-value">+412</div>\n                        <div class="metric-sub">Via Smart Follow-Gate Enforcer</div>', '<div class="metric-value">0</div>\n                        <div class="metric-sub">Via Smart Follow-Gate Enforcer</div>')

# 2. Reset weekly chart bars to 0 with empty state note
chart_empty = """                    <div class="card-header">
                        <div>
                            <h2 class="card-title">Daily Dispatch Activity (Last 7 Days)</h2>
                            <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">Daily automated DMs triggered from Reels and Post comments</div>
                        </div>
                        <div style="display: flex; gap: 8px;">
                            <span class="empty-badge">No dispatch activity yet</span>
                        </div>
                    </div>

                    <div class="chart-bars">
                        <div class="chart-col">
                            <div class="chart-count">0</div>
                            <div class="chart-bar-bg"><div class="chart-bar-fill" style="height: 0%;"></div></div>
                            <div class="chart-day">Mon</div>
                        </div>
                        <div class="chart-col">
                            <div class="chart-count">0</div>
                            <div class="chart-bar-bg"><div class="chart-bar-fill" style="height: 0%;"></div></div>
                            <div class="chart-day">Tue</div>
                        </div>
                        <div class="chart-col">
                            <div class="chart-count">0</div>
                            <div class="chart-bar-bg"><div class="chart-bar-fill" style="height: 0%;"></div></div>
                            <div class="chart-day">Wed</div>
                        </div>
                        <div class="chart-col">
                            <div class="chart-count">0</div>
                            <div class="chart-bar-bg"><div class="chart-bar-fill" style="height: 0%;"></div></div>
                            <div class="chart-day">Thu</div>
                        </div>
                        <div class="chart-col">
                            <div class="chart-count">0</div>
                            <div class="chart-bar-bg"><div class="chart-bar-fill" style="height: 0%;"></div></div>
                            <div class="chart-day">Fri</div>
                        </div>
                        <div class="chart-col">
                            <div class="chart-count">0</div>
                            <div class="chart-bar-bg"><div class="chart-bar-fill" style="height: 0%;"></div></div>
                            <div class="chart-day">Sat</div>
                        </div>
                        <div class="chart-col">
                            <div class="chart-count">0</div>
                            <div class="chart-bar-bg"><div class="chart-bar-fill" style="height: 0%;"></div></div>
                            <div class="chart-day">Sun</div>
                        </div>
                    </div>"""

html = re.sub(r'<div class="card-header">\s*<div>\s*<h2 class="card-title">Daily Dispatch Activity \(Last 7 Days\)</h2>.*?</div>\s*</div>\s*</div>', chart_empty + '</div>', html, flags=re.DOTALL)

# 3. Reset demoRules in fallback JS so even if API network hiccup, fallback shows 0
html = html.replace('const demoRules = [\n                    {\n                        id: "demo_1",\n                        rule_name: "Cooking Recipe & E-Book Auto-DM",\n                        scope: "All Posts",\n                        trigger_keywords: "recipe, guide, book, resep",\n                        require_follow: true,\n                        is_active: 1,\n                        total_triggered: 1420\n                    },\n                    {\n                        id: "demo_2",\n                        rule_name: "VIP 50% Store Discount Coupon",\n                        scope: "Reels /C7x9abc123",\n                        trigger_keywords: "discount, promo, voucher",\n                        require_follow: true,\n                        is_active: 1,\n                        total_triggered: 890\n                    }\n                ];', 'const demoRules = [];')

# 4. Audience View empty state
audience_tbody_empty = """                            <tbody id="audience-tbody">
                                <tr>
                                    <td colspan="6" style="text-align: center; color: var(--text-muted); padding: 48px 16px;">
                                        <div style="font-weight: 500; font-size: 0.875rem; color: var(--text-main); margin-bottom: 4px;">No contacts captured yet</div>
                                        <div style="font-size: 0.75rem;">When users comment on your Instagram posts, their lead profiles and follow status will populate here automatically.</div>
                                    </td>
                                </tr>
                            </tbody>"""

html = re.sub(r'<tbody id="audience-tbody">.*?</tbody>', audience_tbody_empty, html, flags=re.DOTALL)

# Audience metrics summary reset to 0
html = html.replace('<div class="metric-value">1,248</div>', '<div class="metric-value">0</div>')
html = html.replace('<div class="metric-value">982</div>\n                        <div class="metric-sub">78.6% Follower conversion rate</div>', '<div class="metric-value">0</div>\n                        <div class="metric-sub">0% Follower conversion rate</div>')
html = html.replace('<div class="metric-value">845</div>', '<div class="metric-value">0</div>')
html = html.replace('All Leads (1,248)', 'All Leads (0)')
html = html.replace('New Followers (+412)', 'New Followers (0)')
html = html.replace('Existing Followers (570)', 'Existing Followers (0)')
html = html.replace('Unverified (266)', 'Unverified (0)')
html = html.replace('Showing 7 of 1,248 contacts', 'Showing 0 contacts')

# 5. Onboarding Checklist Card insertion above Section 1
onboarding_banner = """                <!-- New User Onboarding Checklist -->
                <div class="card" style="margin-bottom: 24px; border-left: 3px solid var(--text-main);">
                    <div style="padding: 4px 0 12px 0;">
                        <h2 style="font-size: 0.9375rem; font-weight: 600; color: var(--text-main); margin-bottom: 4px;">Getting Started with PushDM</h2>
                        <div style="font-size: 0.75rem; color: var(--text-muted);">Complete these 3 simple steps to launch your first automated comment-to-DM workflow.</div>
                    </div>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px; margin-top: 8px;">
                        <div style="border: 1px solid var(--border-color); border-radius: 6px; padding: 14px; background: var(--bg-surface-subtle); display: flex; gap: 12px; align-items: flex-start;">
                            <div style="width: 22px; height: 22px; border-radius: 50%; background: #10b981; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 700; flex-shrink: 0;">✓</div>
                            <div>
                                <div style="font-size: 0.8125rem; font-weight: 600; color: var(--text-main);">1. Instagram Connected</div>
                                <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">@murojaahdaily.official is connected via Meta Graph API.</div>
                            </div>
                        </div>
                        <div style="border: 1px solid var(--border-color); border-radius: 6px; padding: 14px; background: var(--bg-surface-subtle); display: flex; gap: 12px; align-items: flex-start;">
                            <div style="width: 22px; height: 22px; border-radius: 50%; border: 1.5px solid var(--text-main); color: var(--text-main); display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 700; flex-shrink: 0;">2</div>
                            <div>
                                <div style="font-size: 0.8125rem; font-weight: 600; color: var(--text-main);">2. Create Your First Rule</div>
                                <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">Define trigger keywords (e.g. "price", "link") and auto-reply templates.</div>
                            </div>
                        </div>
                        <div style="border: 1px solid var(--border-color); border-radius: 6px; padding: 14px; background: var(--bg-surface-subtle); display: flex; gap: 12px; align-items: flex-start;">
                            <div style="width: 22px; height: 22px; border-radius: 50%; border: 1.5px solid var(--text-subtle); color: var(--text-subtle); display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 700; flex-shrink: 0;">3</div>
                            <div>
                                <div style="font-size: 0.8125rem; font-weight: 600; color: var(--text-main);">3. Test Live Comment</div>
                                <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">Comment on your post from any user account to test instant DM delivery.</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Section 1: Weekly Dispatch Performance Chart -->"""

html = html.replace('<!-- Section 1: Weekly Dispatch Performance Chart -->', onboarding_banner)

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)

print("Dashboard successfully sanitized to clean Day-1 experience!")
