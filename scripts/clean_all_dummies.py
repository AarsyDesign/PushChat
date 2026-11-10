import re

with open('/opt/data/work/pushchat/static/dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Perbaiki tag </div></div> penutup tidak seimbang pada baris 2458
old_chart_close = """                    <div class="chart-bars">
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
                    </div></div>"""

new_chart_close = """                    <div class="chart-bars">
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

if old_chart_close in content:
    content = content.replace(old_chart_close, new_chart_close)
    print("Fixed extra </div> in chart-bars!")
else:
    print("WARNING: old_chart_close not found")

# 2. Ganti seluruh Section 2 (Conversion Funnel & Top Performing Campaigns) dan Section 3 (Recent Delivery Log) menjadi Day-1 Real State murni
old_section_2_3 = """                <!-- Section 2: Conversion Funnel & Top Performing Posts -->
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-bottom: 24px;">
                    <!-- Conversion Funnel Report -->
                    <div class="card">
                        <div class="card-header">
                            <h2 class="card-title">Comment-to-Click Conversion Funnel</h2>
                        </div>

                        <div style="display: flex; flex-direction: column; gap: 16px;">
                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">1. Inbound Comments Detected</span>
                                    <strong>2,450</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px;">
                                    <div style="width:100%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>

                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">2. Direct Messages Dispatched</span>
                                    <strong>2,310 (94.3%)</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px;">
                                    <div style="width:94.3%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>

                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">3. Destination Link Clicks</span>
                                    <strong>1,842 (79.7%)</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px;">
                                    <div style="width:79.7%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>

                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">4. Follow-Gate Unlock Actions</span>
                                    <strong>412 (17.8%)</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px;">
                                    <div style="width:17.8%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Top Performing Automation Campaigns -->
                    <div class="card">
                        <div class="card-header">
                            <h2 class="card-title">Top Performing Campaigns</h2>
                        </div>

                        <div style="overflow-x: auto;">
                            <table class="rules-table">
                                <thead>
                                    <tr>
                                        <th>Campaign</th>
                                        <th>Keywords</th>
                                        <th>DMs</th>
                                        <th>CTR</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td><strong>Recipe & Guide E-Book</strong></td>
                                        <td><span class="tag">recipe</span></td>
                                        <td>1,420</td>
                                        <td><strong>83.5%</strong></td>
                                    </tr>
                                    <tr>
                                        <td><strong>VIP Store Discount Voucher</strong></td>
                                        <td><span class="tag">discount</span></td>
                                        <td>890</td>
                                        <td><strong>74.2%</strong></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- Section 3: Recent Automated Delivery Audit Table -->
                <div class="card">
                    <div class="card-header">
                        <div>
                            <h2 class="card-title">Recent Automated Inbound & Delivery Log</h2>
                            <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">Real-time stream of triggers detected from Meta Graph API webhook</div>
                        </div>
                        <a href="#history" onclick="navigate('history', event)" class="empty-badge" style="text-decoration:none; cursor:pointer;">View Full Log &rarr;</a>
                    </div>

                    <div style="overflow-x: auto;">
                        <table class="rules-table">
                            <thead>
                                <tr>
                                    <th>Timestamp</th>
                                    <th>Instagram User</th>
                                    <th>Trigger Keyword</th>
                                    <th>Post / Reel</th>
                                    <th>Status</th>
                                    <th>Follow-Gate</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td style="color:var(--text-muted);">Just now</td>
                                    <td>@sarah.foodies</td>
                                    <td><span class="tag">recipe</span></td>
                                    <td>Reels #104: Rendang Daging</td>
                                    <td><span class="badge-active">Delivered</span></td>
                                    <td style="color:var(--text-muted);">Verified (Following)</td>
                                </tr>
                                <tr>
                                    <td style="color:var(--text-muted);">2 mins ago</td>
                                    <td>@budi_santoso</td>
                                    <td><span class="tag">discount</span></td>
                                    <td>Post #89: Flash Sale Promo</td>
                                    <td><span class="badge-active">Delivered</span></td>
                                    <td style="color:var(--text-muted);">Unlocked Link</td>
                                </tr>
                                <tr>
                                    <td style="color:var(--text-muted);">7 mins ago</td>
                                    <td>@dina_kitchen</td>
                                    <td><span class="tag">recipe</span></td>
                                    <td>Reels #104: Rendang Daging</td>
                                    <td><span class="badge-active">Delivered</span></td>
                                    <td style="color:var(--text-muted);">Verified (Following)</td>
                                </tr>
                                <tr>
                                    <td style="color:var(--text-muted);">15 mins ago</td>
                                    <td>@rizky_amalia</td>
                                    <td><span class="tag">guide</span></td>
                                    <td>Reels #102: Food Cost Calculator</td>
                                    <td><span class="badge-active">Delivered</span></td>
                                    <td style="color:var(--text-muted);">New Follower (+1)</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>"""

new_section_2_3 = """                <!-- Section 2: Conversion Funnel & Top Performing Posts -->
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-bottom: 24px;">
                    <!-- Conversion Funnel Report -->
                    <div class="card">
                        <div class="card-header">
                            <div>
                                <h2 class="card-title">Comment-to-Click Conversion Funnel</h2>
                                <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">End-to-end automation telemetry</div>
                            </div>
                            <span class="empty-badge">0 total triggers</span>
                        </div>

                        <div style="display: flex; flex-direction: column; gap: 16px;">
                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">1. Inbound Comments Detected</span>
                                    <strong>0</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px; overflow:hidden;">
                                    <div style="width:0%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>

                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">2. Direct Messages Dispatched</span>
                                    <strong>0 (0%)</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px; overflow:hidden;">
                                    <div style="width:0%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>

                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">3. Destination Link Clicks</span>
                                    <strong>0 (0%)</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px; overflow:hidden;">
                                    <div style="width:0%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>

                            <div>
                                <div style="display:flex; justify-content:space-between; font-size:0.8125rem; margin-bottom:4px;">
                                    <span style="color:var(--text-muted);">4. Follow-Gate Unlock Actions</span>
                                    <strong>0 (0%)</strong>
                                </div>
                                <div style="height:6px; background:var(--bg-surface-subtle); border-radius:3px; overflow:hidden;">
                                    <div style="width:0%; height:100%; background:var(--text-main); border-radius:3px;"></div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Top Performing Automation Campaigns -->
                    <div class="card">
                        <div class="card-header">
                            <div>
                                <h2 class="card-title">Top Performing Campaigns</h2>
                                <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">Highest engagement automation triggers</div>
                            </div>
                            <span class="empty-badge">No campaigns launched</span>
                        </div>

                        <div style="padding: 36px 16px; text-align: center; color: var(--text-muted);">
                            <div style="font-size: 0.8125rem; font-weight: 600; color: var(--text-main); margin-bottom: 4px;">No active campaigns running</div>
                            <div style="font-size: 0.75rem;">Create and deploy automation rules to track campaign click-through rates and DM dispatches.</div>
                        </div>
                    </div>
                </div>

                <!-- Section 3: Recent Automated Delivery Audit Table -->
                <div class="card">
                    <div class="card-header">
                        <div>
                            <h2 class="card-title">Recent Automated Inbound & Delivery Log</h2>
                            <div style="font-size: 0.75rem; color: var(--text-muted); margin-top: 2px;">Real-time stream of triggers detected from Meta Graph API webhook</div>
                        </div>
                        <span class="empty-badge">0 events</span>
                    </div>

                    <div style="overflow-x: auto;">
                        <table class="rules-table">
                            <thead>
                                <tr>
                                    <th>Timestamp</th>
                                    <th>Instagram User</th>
                                    <th>Trigger Keyword</th>
                                    <th>Post / Reel</th>
                                    <th>Status</th>
                                    <th>Follow-Gate</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td colspan="6" style="text-align: center; color: var(--text-muted); padding: 40px 16px;">
                                        <div style="font-size: 0.8125rem; font-weight: 600; color: var(--text-main); margin-bottom: 4px;">No inbound webhook triggers received yet</div>
                                        <div style="font-size: 0.75rem;">When an Instagram user comments on your post, delivery status will stream here automatically.</div>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>"""

if old_section_2_3 in content:
    content = content.replace(old_section_2_3, new_section_2_3)
    print("Cleaned dummy data from Section 2 & 3 in Dashboard!")
else:
    print("WARNING: old_section_2_3 not found")

# 3. Ubah akun Instagram aktif di dropdown & header dari dummy @dimsum.brand ke akun resmi @murojaahdaily.official
content = content.replace('@dimsum.brand (Instagram)', '@murojaahdaily.official (Instagram)')
content = content.replace("switchActiveAccount('@dimsum.brand', 'Instagram', this)", "switchActiveAccount('@murojaahdaily.official', 'Instagram', this)")
content = content.replace("openDisconnectModal('@dimsum.brand')", "openDisconnectModal('@murojaahdaily.official')")
content = content.replace('>@dimsum.brand<', '>@murojaahdaily.official<')
content = content.replace('<h4>@dimsum.brand</h4>', '<h4>@murojaahdaily.official</h4>')
content = content.replace('DS\n                                        <div class="account-status-dot"', 'MO\n                                        <div class="account-status-dot"')
content = content.replace('Dimsum Official FB (ID: 10842918)', 'Murojaah Daily FB Page (ID: 10482910)')

# Bersihkan juga dummy client lainnya (@fashion.studio, Toko Roti Prima, @gadget.zone) dari dropdown agar murni 1 akun terhubung Day-1
old_dropdown_items = """                        <div class="account-dropdown-item" onclick="switchActiveAccount('@fashion.studio', 'Instagram', this)">
                            <div style="display:flex; align-items:center; gap:8px;">
                                <span class="status-dot"></span>
                                <div>
                                    <div style="font-size:0.8125rem; color:var(--text-main);">@fashion.studio</div>
                                    <div style="font-size:0.6875rem; color:var(--text-muted);">Instagram Business</div>
                                </div>
                            </div>
                        </div>
                        <div class="account-dropdown-item" onclick="switchActiveAccount('Toko Roti Prima', 'Facebook Page', this)">
                            <div style="display:flex; align-items:center; gap:8px;">
                                <span class="status-dot"></span>
                                <div>
                                    <div style="font-size:0.8125rem; color:var(--text-main);">Toko Roti Prima</div>
                                    <div style="font-size:0.6875rem; color:var(--text-muted);">Facebook Page Bridge</div>
                                </div>
                            </div>
                        </div>
                        <div class="account-dropdown-item" onclick="switchActiveAccount('@gadget.zone', 'Threads', this)">
                            <div style="display:flex; align-items:center; gap:8px;">
                                <span class="status-dot"></span>
                                <div>
                                    <div style="font-size:0.8125rem; color:var(--text-main);">@gadget.zone</div>
                                    <div style="font-size:0.6875rem; color:var(--text-muted);">Threads Account</div>
                                </div>
                            </div>
                        </div>"""

new_dropdown_items = """                        <!-- Add client accounts as you grow -->"""

if old_dropdown_items in content:
    content = content.replace(old_dropdown_items, new_dropdown_items)
    print("Cleaned extra dummy accounts from dropdown menu!")
else:
    print("WARNING: old_dropdown_items not found in dropdown")

content = content.replace('Active Agency Workspaces (4 / 10)', 'Active Workspaces (1 / 10)')
content = content.replace('4 of 10 Client Account Slots Active', '1 of 10 Client Account Slots Active')

# Bersihkan juga fallback dummy demo di JS (loadRules)
content = content.replace('document.getElementById(\'stat-active-rules\').textContent = "2";', 'document.getElementById(\'stat-active-rules\').textContent = "0";')
content = content.replace('document.getElementById(\'stat-total-dm\').textContent = "2,310";', 'document.getElementById(\'stat-total-dm\').textContent = "0";')

# Bersihkan dummy conversations di Live Inbox agar saat Day-1 murni kosong
old_inbox_threads = """                            <!-- Thread 1 (Active) -->
                            <div class="thread-item active" onclick="selectThread(this, 'sarah.foodies', 'SF', 'Reels #104 • Beef Rendang Guide', 'recipe', 'New Follower', '4 DMs Sent • 3 Link Clicks', '248ms')">
                                <div class="user-avatar-circle" style="width:34px; height:34px;">SF</div>
                                <div class="thread-content">
                                    <div class="thread-top">
                                        <span class="thread-user">@sarah.foodies</span>
                                        <span class="thread-time">Just now</span>
                                    </div>
                                    <div class="thread-snippet">Thanks! The link opened right away...</div>
                                    <div class="thread-meta">
                                        <span class="tag">recipe</span>
                                        <span class="status-pill new-follower" style="font-size:0.625rem; padding:1px 5px;">Follow-Gate OK</span>
                                    </div>
                                </div>
                            </div>
                            <!-- Thread 2 -->
                            <div class="thread-item" onclick="selectThread(this, 'budi_santoso', 'BS', 'Post #89 • Flash Sale Promo', 'discount', 'Following', '2 DMs Sent • 2 Link Clicks', '310ms')">
                                <div class="user-avatar-circle" style="width:34px; height:34px;">BS</div>
                                <div class="thread-content">
                                    <div class="thread-top">
                                        <span class="thread-user">@budi_santoso</span>
                                        <span class="thread-time">4m ago</span>
                                    </div>
                                    <div class="thread-snippet">Until what time is the discount code valid?</div>
                                    <div class="thread-meta">
                                        <span class="tag">discount</span>
                                        <span class="status-pill following" style="font-size:0.625rem; padding:1px 5px;">Following</span>
                                    </div>
                                </div>
                            </div>
                            <!-- Thread 3 -->
                            <div class="thread-item" onclick="selectThread(this, 'hawksblack.id', 'HB', 'Reels #99 • AI Coding Agent', 'link', 'New Follower', '8 DMs Sent • 6 Link Clicks', '195ms')">
                                <div class="user-avatar-circle" style="width:34px; height:34px;">HB</div>
                                <div class="thread-content">
                                    <div class="thread-top">
                                        <span class="thread-user">@hawksblack.id</span>
                                        <span class="thread-time">2h ago</span>
                                    </div>
                                    <div class="thread-snippet">Can I forward webhooks to my local server?</div>
                                    <div class="thread-meta">
                                        <span class="tag">link</span>
                                        <span class="status-pill new-follower" style="font-size:0.625rem; padding:1px 5px;">Follow-Gate OK</span>
                                    </div>
                                </div>
                            </div>
                            <!-- Thread 4 -->
                            <div class="thread-item" onclick="selectThread(this, 'dina_kitchen', 'DK', 'Reels #104 • Beef Rendang Guide', 'recipe', 'New Follower', '1 DM Sent • 1 Link Click', '420ms')">
                                <div class="user-avatar-circle" style="width:34px; height:34px;">DK</div>
                                <div class="thread-content">
                                    <div class="thread-top">
                                        <span class="thread-user">@dina_kitchen</span>
                                        <span class="thread-time">18m ago</span>
                                    </div>
                                    <div class="thread-snippet">rendang recipe please</div>
                                    <div class="thread-meta">
                                        <span class="tag">recipe</span>
                                        <span class="status-pill following" style="font-size:0.625rem; padding:1px 5px;">Following</span>
                                    </div>
                                </div>
                            </div>"""

new_inbox_threads = """                            <div style="padding: 32px 16px; text-align: center; color: var(--text-muted);">
                                <div style="font-size: 0.8125rem; font-weight: 600; color: var(--text-main); margin-bottom: 4px;">No active conversations</div>
                                <div style="font-size: 0.75rem;">Inbound comment-triggered conversations will stream here live.</div>
                            </div>"""

if old_inbox_threads in content:
    content = content.replace(old_inbox_threads, new_inbox_threads)
    print("Cleaned dummy inbox threads!")
else:
    print("WARNING: old_inbox_threads not found")

# Perbaiki status dot di CSS agar warna hijau aktif natural
content = content.replace('--status-dot: #09090B;', '--status-dot: #10B981;')
content = content.replace('--status-dot: #FFFFFF;', '--status-dot: #10B981;')

# Tulis kembali file static/dashboard.html
with open('/opt/data/work/pushchat/static/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Sinkronkan juga ke index.html
with open('/opt/data/work/pushchat/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: static/dashboard.html and index.html successfully updated!")
