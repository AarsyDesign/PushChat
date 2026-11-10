import re

with open('/opt/data/work/pushchat/static/dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Bersihkan view-inbox dari dummy Sarah Foodies
# Ganti badge "6 Live" menjadi "0 Live"
html = html.replace('<span class="status-pill" style="font-size:0.6875rem;">6 Live</span>', '<span class="status-pill" style="font-size:0.6875rem;">0 Live</span>')

# Di middle pane view-inbox:
old_middle_pane = """                    <!-- Middle Pane: Active Conversation & DM Dispatch History -->
                    <div class="inbox-pane">
                        <div class="inbox-pane-header">
                            <div style="display:flex; align-items:center; gap:10px;">
                                <div id="chat-header-avatar" class="user-avatar-circle" style="width:28px; height:28px;">SF</div>
                                <div>
                                    <div id="chat-header-user" style="font-size:0.8125rem; font-weight:600; color:var(--text-main);">@sarah.foodies</div>
                                    <div style="font-size:0.6875rem; color:var(--text-muted);">Instagram Direct Messaging &bull; Window 24h Active</div>
                                </div>
                            </div>
                            <div style="display:flex; gap:8px;">
                                <span class="status-pill following" style="font-size:0.6875rem;">Verified Follower</span>
                            </div>
                        </div>

                        <!-- Chat Messages Stream -->
                        <div id="chat-stream-body" class="chat-stream-body">
                            <!-- Inbound Public Trigger Notification -->
                            <div style="text-align:center; margin: 4px 0;">
                                <span style="font-size:0.6875rem; color:var(--text-muted); background:var(--bg-surface); padding:3px 10px; border-radius:12px; border:1px solid var(--border-color);">
                                    Triggered by comment: <strong>"can you send me the beef rendang recipe link please"</strong> on Reels #104
                                </span>
                            </div>

                            <!-- Bot Public Comment Reply Notice -->
                            <div class="chat-bubble-wrap inbound" style="max-width:90%;">
                                <div class="chat-sender-label">
                                    <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>
                                    Automated Public Comment Reply (Random Variant #2)
                                </div>
                                <div class="chat-bubble-box" style="font-style:italic; font-size:0.75rem;">
                                    "The secret beef rendang recipe guide has just been delivered to your DM inbox! Check it out."
                                </div>
                                <div class="chat-bubble-meta">HTTP 200 &bull; Comment reply posted in 218ms</div>
                            </div>

                            <!-- Bot Automated Private DM Dispatch -->
                            <div class="chat-bubble-wrap outbound">
                                <div class="chat-sender-label" style="color:var(--text-muted);">PushDM Automation Bot</div>
                                <div class="chat-bubble-box">
                                    Hello Sarah! Here is the complete step-by-step beef rendang recipe guide you requested:
                                    <div class="chat-link-card">
                                        <div style="display:flex; align-items:center; gap:8px;">
                                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg>
                                            <span>Open Recipe PDF Guide</span>
                                        </div>
                                        <span style="font-size:0.6875rem; text-decoration:underline;">aarsydesign.github.io</span>
                                    </div>
                                </div>
                                <div class="chat-bubble-meta">HTTP 200 &bull; Sent via Meta Direct Graph API in 248ms</div>
                            </div>
                        </div>

                        <!-- Chat Composer -->
                        <div class="chat-input-bar">
                            <input type="text" id="human-reply-input" class="form-control" placeholder="Type a direct human reply..." style="flex:1; font-size:0.8125rem;">
                            <button class="btn btn-primary" onclick="sendHumanReply()" style="padding:8px 16px; font-size:0.8125rem;">
                                Send
                            </button>
                        </div>
                    </div>

                    <!-- Right Pane: Lead Context & Live Meta Telemetry -->
                    <div class="inbox-pane">
                        <div class="inbox-pane-header">
                            <span class="inbox-pane-title">
                                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <line x1="12" y1="16" x2="12" y2="12"></line>
                                    <line x1="12" y1="8" x2="12.01" y2="8"></line>
                                </svg>
                                Lead Telemetry
                            </span>
                        </div>
                        <div class="context-body">
                            <div class="context-section">
                                <div class="context-label">Instagram Lead Profile</div>
                                <div style="display:flex; align-items:center; gap:8px; margin-top:4px;">
                                    <div class="user-avatar-circle" style="width:24px; height:24px; font-size:10px;">SF</div>
                                    <div>
                                        <div style="font-size:0.8125rem; font-weight:600; color:var(--text-main);">Sarah Wijaya</div>
                                        <div style="font-size:0.6875rem; color:var(--text-muted);">IG User ID: 178414053928190</div>
                                    </div>
                                </div>
                            </div>

                            <div class="context-section">
                                <div class="context-label">Origin Media & Post</div>
                                <div style="font-size:0.75rem; color:var(--text-main); font-weight:500;">Reels #104 &bull; Beef Rendang Guide</div>
                                <div style="font-size:0.6875rem; color:var(--text-muted); margin-top:2px;">Published 2 days ago &bull; 12.4K Views</div>
                            </div>

                            <div class="context-section">
                                <div class="context-label">Triggered Keyword</div>
                                <span class="tag-badge">recipe</span>
                            </div>

                            <div class="context-section">
                                <div class="context-label">Follow-Gate Status</div>
                                <div style="margin-top:4px;">
                                    <span class="status-pill following" style="font-size:0.6875rem;">Follower Converted</span>
                                </div>
                                <div style="font-size:0.6875rem; color:var(--text-muted); margin-top:4px;">Unlocked link after following @creatorbrand.id</div>
                            </div>

                            <div class="context-section">
                                <div class="context-label">Engagement Accumulator</div>
                                <div style="font-size:0.75rem; color:var(--text-main); font-weight:600;">4 DMs Sent &bull; 3 Link Clicks</div>
                                <div style="font-size:0.6875rem; color:var(--text-muted); margin-top:2px;">Last interaction: 12 minutes ago</div>
                            </div>

                            <div class="context-section">
                                <div class="context-label">API Diagnostic Telemetry</div>
                                <div style="font-size:0.6875rem; color:var(--text-muted); font-family:monospace; line-height:1.6;">
                                    Graph API: v21.0<br>
                                    Delivery Latency: 248 ms<br>
                                    App Scoped ID: asid_9921<br>
                                    Rate Limit: 2 / 200 req/hr
                                </div>
                            </div>
                        </div>
                    </div>"""

new_middle_pane = """                    <!-- Middle Pane: Active Conversation & DM Dispatch History -->
                    <div class="inbox-pane">
                        <div class="inbox-pane-header">
                            <div style="display:flex; align-items:center; gap:10px;">
                                <div id="chat-header-avatar" class="user-avatar-circle" style="width:28px; height:28px; background:var(--border-color); color:var(--text-muted);">--</div>
                                <div>
                                    <div id="chat-header-user" style="font-size:0.8125rem; font-weight:600; color:var(--text-main);">No conversation selected</div>
                                    <div style="font-size:0.6875rem; color:var(--text-muted);">Instagram Direct Messaging &bull; Standby</div>
                                </div>
                            </div>
                            <div style="display:flex; gap:8px;">
                                <span class="status-pill" style="font-size:0.6875rem;">Idle</span>
                            </div>
                        </div>

                        <!-- Chat Messages Stream (Day-1 Empty State) -->
                        <div id="chat-stream-body" class="chat-stream-body" style="display:flex; align-items:center; justify-content:center;">
                            <div style="text-align:center; padding:48px 24px; color:var(--text-muted); max-width:320px;">
                                <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="margin: 0 auto 12px auto; display:block; opacity:0.6;">
                                    <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
                                </svg>
                                <div style="font-size:0.875rem; font-weight:600; color:var(--text-main); margin-bottom:4px;">No Thread Selected</div>
                                <div style="font-size:0.75rem; line-height:1.4;">When an Instagram user triggers a comment automation, the live thread and delivery payload will stream here.</div>
                            </div>
                        </div>

                        <!-- Chat Composer -->
                        <div class="chat-input-bar">
                            <input type="text" id="human-reply-input" class="form-control" placeholder="Select an active conversation to reply..." style="flex:1; font-size:0.8125rem;" disabled>
                            <button class="btn btn-primary" onclick="sendHumanReply()" style="padding:8px 16px; font-size:0.8125rem;" disabled>
                                Send
                            </button>
                        </div>
                    </div>

                    <!-- Right Pane: Lead Context & Live Meta Telemetry -->
                    <div class="inbox-pane">
                        <div class="inbox-pane-header">
                            <span class="inbox-pane-title">
                                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <line x1="12" y1="16" x2="12" y2="12"></line>
                                    <line x1="12" y1="8" x2="12.01" y2="8"></line>
                                </svg>
                                Lead Telemetry
                            </span>
                        </div>
                        <div class="context-body" style="display:flex; align-items:center; justify-content:center; height:100%;">
                            <div style="text-align:center; padding:32px 16px; color:var(--text-muted);">
                                <div style="font-size:0.8125rem; font-weight:600; color:var(--text-main); margin-bottom:4px;">No Lead Data</div>
                                <div style="font-size:0.75rem; line-height:1.4;">Select a conversation to view lead profile, origin media, and webhook telemetry.</div>
                            </div>
                        </div>
                    </div>"""

if old_middle_pane in html:
    html = html.replace(old_middle_pane, new_middle_pane)
    print("Replaced inbox middle and right pane with clean Empty State!")
else:
    print("WARNING: old_middle_pane not found!")

# 2. Bersihkan view-accounts dari dummy Client 2, 3, 4 (fashion.studio, Toko Roti, gadget.zone)
# Dan perbaiki Client 1 agar dispatch quotanya 0 DMs sent, bukan 2.481 DMs
html = html.replace('1 of 10 Client Account Slots Active', '1 of 1 Account Slot Active')
html = html.replace('Manage up to 10 brand handles simultaneously with multi-operator role isolation.', 'Official Meta Graph API connection for automated Comment-to-DM workflows.')
html = html.replace('<div class="quota-progress-fill" style="width: 100%;"></div>', '<div class="quota-progress-fill" style="width: 0%;"></div>')
html = html.replace('<span>2.481 DMs sent this month</span>', '<span>0 DMs sent this month</span>')

# Cari Client 2 sampai akhir accounts-cards-grid
old_extra_accounts_pattern = r'<!-- Client 2: @fashion\.studio \(Instagram\) -->.*?</div>\s*</div>\s*</div>\s*(?=<!-- View: Billing)'
match = re.search(r'<!-- Client 2: @fashion\.studio \(Instagram\) -->[\s\S]*?(?=<!-- View: Billing)', html)
if match:
    # Kita hanya menyisakan penutup container accounts-cards-grid dan view-accounts
    html = html[:match.start()] + '                </div>\n            </div>\n\n' + html[match.end():]
    print("Removed dummy accounts fashion.studio, Toko Roti, gadget.zone from view-accounts!")
else:
    print("WARNING: Client 2 block not found!")

# 3. Bersihkan view-billing dari saldo fiktif Rp 250.000 menjadi Rp 0
html = html.replace('<span style="font-size:1.5rem; font-weight:700; color:var(--text-main);" id="wallet-balance-val">Rp 250.000</span>', '<span style="font-size:1.5rem; font-weight:700; color:var(--text-main);" id="wallet-balance-val">Rp 0</span>')

# 4. Bersihkan view-settings dari Tenant ID fiktif dan pastikan tenant murni
html = html.replace('tnt_pushdm_official_8829', 'tnt_pushdm_live')
html = html.replace('https://api.pushchat.biz.id/v1', 'https://pushdm.biz.id/api/v1')

# 5. Di view-rules: bersihkan placeholder form agar general (bukan Summer Recipe)
html = html.replace('placeholder="e.g. Summer Recipe Guide Reels Promo"', 'placeholder="e.g. Welcome DM & Lead Magnet Promo"')
html = html.replace('placeholder="e.g. recipe, link, guide, discount, mau"', 'placeholder="e.g. LINK, MAU, INFO"')
html = html.replace('@creatorbrand.id', '@murojaahdaily.official')
html = html.replace('<span id="preview-user-comment">recipe</span>', '<span id="preview-user-comment">LINK</span>')
html = html.replace('<div class="chat-bubble-user" id="preview-user-bubble">\n                                            recipe\n                                        </div>', '<div class="chat-bubble-user" id="preview-user-bubble">\n                                            LINK\n                                        </div>')
html = html.replace('Open Download Guide', 'Access Link')
html = html.replace('Open Guide', 'Access Link')
html = html.replace('https://mybrand.com/exclusive-guide', 'https://murojaahdaily.com')

with open('/opt/data/work/pushchat/static/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

with open('/opt/data/work/pushchat/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("SUCCESS: Full cleanup completed across all views!")
