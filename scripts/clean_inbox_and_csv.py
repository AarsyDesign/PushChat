import re

with open('/opt/data/work/pushchat/static/dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Ganti bagian Middle Pane dan Right Pane di view-inbox
inbox_target = """                    <!-- Middle Pane: Active Conversation & DM Dispatch History -->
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
                                <div class="chat-bubble-meta">Delivered &bull; Follow-Gate Verified &bull; Just now</div>
                            </div>

                            <!-- User Direct Reply -->
                            <div class="chat-bubble-wrap inbound">
                                <div class="chat-sender-label">@sarah.foodies</div>
                                <div class="chat-bubble-box">
                                    Thanks! The link opened right away. This is super helpful for my upcoming dinner.
                                </div>
                                <div class="chat-bubble-meta">Direct Inbound &bull; Just now</div>
                            </div>
                        </div>

                        <!-- Manual Response / Live Human Handover Bar -->
                        <div class="chat-compose-area">
                            <input type="text" class="chat-compose-input" placeholder="Type a direct human reply (Free 24h Messaging Window)..." onkeydown="if(event.key==='Enter') sendMockReply(this)">
                            <button class="btn btn-primary" style="padding:7px 14px; font-size:0.75rem;" onclick="sendMockReply(document.querySelector('.chat-compose-input'))">
                                Send
                            </button>
                        </div>
                    </div>

                    <!-- Right Pane: Telemetry & Lead Intelligence -->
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
                            <span class="status-pill following" style="font-size:0.6875rem;">Verified</span>
                        </div>
                        <div class="context-body">
                            <!-- Profile Overview -->
                            <div class="context-profile-card">
                                <div id="meta-avatar" class="context-avatar">SF</div>
                                <div id="meta-user" style="font-weight:600; font-size:0.875rem; color:var(--text-main);">@sarah.foodies</div>
                                <div style="font-size:0.75rem; color:var(--text-muted); margin-top:2px;">IG User ID: 178414053928190</div>
                            </div>

                            <!-- Origin & Rule Trigger -->
                            <div class="context-field-group">
                                <span class="context-field-label">Origin Media</span>
                                <span id="meta-source" class="context-field-val">Reels #104 &bull; Beef Rendang Guide</span>
                            </div>

                            <div class="context-field-group">
                                <span class="context-field-label">Triggered Keyword</span>
                                <div><span id="meta-keyword" class="tag">recipe</span></div>
                            </div>

                            <div class="context-field-group">
                                <span class="context-field-label">Follow-Gate Status</span>
                                <div><span id="meta-follow" class="status-pill new-follower">Follower Converted</span></div>
                            </div>

                            <div class="context-field-group">
                                <span class="context-field-label">Engagement Accumulator</span>
                                <span id="meta-engagement" class="context-field-val">4 DMs Sent &bull; 3 Link Clicks</span>
                            </div>

                            <!-- Meta Webhook Diagnostic Specs -->
                            <div style="margin-top:8px;">
                                <span class="context-field-label" style="margin-bottom:6px; display:block;">API Diagnostic Telemetry</span>
                                <div class="telemetry-row">
                                    <span class="telemetry-label">Meta Graph API</span>
                                    <span class="telemetry-val">v21.0</span>
                                </div>
                                <div class="telemetry-row">
                                    <span class="telemetry-label">Delivery Latency</span>
                                    <span id="meta-latency" class="telemetry-val">248 ms</span>
                                </div>
                                <div class="telemetry-row">
                                    <span class="telemetry-label">HMAC SHA-256</span>
                                    <span class="telemetry-val">Verified Valid</span>
                                </div>
                                <div class="telemetry-row">
                                    <span class="telemetry-label">24h Window</span>
                                    <span class="telemetry-val">Open (23h 58m left)</span>
                                </div>
                            </div>
                        </div>
                    </div>"""

inbox_replacement = """                    <!-- Middle Pane: Active Conversation & DM Dispatch History -->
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

                        <!-- Manual Response / Live Human Handover Bar -->
                        <div class="chat-compose-area">
                            <input type="text" class="chat-compose-input" placeholder="Select an active conversation to reply..." disabled>
                            <button class="btn btn-primary" style="padding:7px 14px; font-size:0.75rem;" disabled>
                                Send
                            </button>
                        </div>
                    </div>

                    <!-- Right Pane: Telemetry & Lead Intelligence -->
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
                            <span class="status-pill" style="font-size:0.6875rem;">Standby</span>
                        </div>
                        <div class="context-body" style="display:flex; align-items:center; justify-content:center; height:100%;">
                            <div style="text-align:center; padding:32px 16px; color:var(--text-muted);">
                                <div style="font-size:0.8125rem; font-weight:600; color:var(--text-main); margin-bottom:4px;">No Lead Selected</div>
                                <div style="font-size:0.75rem; line-height:1.4;">Select a conversation to inspect user telemetry, origin media, and webhook latency.</div>
                            </div>
                        </div>
                    </div>"""

if inbox_target in html:
    html = html.replace(inbox_target, inbox_replacement)
    print("Cleaned inbox middle and right panes!")
else:
    print("ERROR: inbox_target not found!")

# Bersihkan export CSV dummy rows
csv_target = """        function exportAudienceCSV() {
            const csvRows = [
                ['Username', 'Origin Source', 'Keyword', 'Follow Status', 'Tags', 'DMs Sent', 'Clicks', 'Last Active'],
                ['sarah.foodies', 'Reels #104 Rendang', 'recipe', 'New Follower', 'Food & Beverage; Recipe E-Book', '4', '3', 'Just now'],
                ['budi_santoso', 'Post #89 Flash Sale', 'discount', 'Following', 'Shopee Voucher; VIP Member', '2', '2', '4 mins ago'],
                ['dina_kitchen', 'Reels #104 Rendang', 'recipe', 'New Follower', 'Culinary Arts', '1', '1', '18 mins ago'],
                ['rizky_amalia', 'Reels #102 Calculator', 'guide', 'Following', 'F&B Business; Templates', '5', '4', '1 hour ago'],
                ['hawksblack.id', 'Reels #99 AI Agent', 'link', 'New Follower', 'AI Technology; SaaS Dev', '8', '6', '2 hours ago'],
                ['andi_novan', 'Post #76 Dropship', 'katalog', 'Unverified', 'E-Commerce', '1', '0', '5 hours ago'],
                ['malz_creative', 'Reels #104 Rendang', 'recipe', 'Following', 'Culinary Arts', '3', '3', 'Yesterday']
            ];"""

csv_replacement = """        function exportAudienceCSV() {
            const csvRows = [
                ['Username', 'Origin Source', 'Keyword', 'Follow Status', 'Tags', 'DMs Sent', 'Clicks', 'Last Active']
            ];"""

if csv_target in html:
    html = html.replace(csv_target, csv_replacement)
    print("Cleaned CSV export dummy data!")
else:
    print("ERROR: csv_target not found!")

with open('/opt/data/work/pushchat/static/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

with open('/opt/data/work/pushchat/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved files successfully!")
