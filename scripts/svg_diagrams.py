"""
Module containing SVG vector diagrams for Figures 1 to 16 of the RoyalWheels DevOps Report.
"""

def get_fig1_svg():
    return '''<svg viewBox="0 0 740 200" width="100%" height="200" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <linearGradient id="g1" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#3b82f6"/><stop offset="1%" stop-color="#1d4ed8"/></linearGradient>
    <linearGradient id="g2" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#0284c7"/><stop offset="1%" stop-color="#0369a1"/></linearGradient>
    <linearGradient id="g3" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#6366f1"/><stop offset="1%" stop-color="#4f46e5"/></linearGradient>
    <linearGradient id="g4" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#0d9488"/><stop offset="1%" stop-color="#0f766e"/></linearGradient>
    <linearGradient id="g5" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#f59e0b"/><stop offset="1%" stop-color="#d97706"/></linearGradient>
    <linearGradient id="g6" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#10b981"/><stop offset="1%" stop-color="#059669"/></linearGradient>
    <marker id="ar1" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#64748b"/>
    </marker>
  </defs>

  <!-- Layer 1: Presentation -->
  <g transform="translate(10, 8)">
    <rect width="130" height="26" rx="4" fill="url(#g1)" />
    <text x="65" y="17" fill="#fff" font-size="8.5" font-weight="700" text-anchor="middle">Presentation Tier</text>
    <rect x="140" y="0" width="590" height="26" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="155" y="17" fill="#0f172a" font-size="8.5" font-weight="600">Client Web UI</text>
    <text x="240" y="17" fill="#64748b" font-size="7.8">Vanilla HTML5, Glassmorphic CSS3, Vanilla JS (Fetch API), WhiteNoise Compressed Static Storage</text>
  </g>
  <line x1="75" y1="34" x2="75" y2="40" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar1)"/>

  <!-- Layer 2: Gateway -->
  <g transform="translate(10, 41)">
    <rect width="130" height="26" rx="4" fill="url(#g2)" />
    <text x="65" y="17" fill="#fff" font-size="8.5" font-weight="700" text-anchor="middle">Gateway / Ingress Tier</text>
    <rect x="140" y="0" width="590" height="26" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="155" y="17" fill="#0f172a" font-size="8.5" font-weight="600">AWS ALB & Ingress</text>
    <text x="270" y="17" fill="#64748b" font-size="7.8">TLS Termination (:443), SSL Redirect, Path-based Ingress Controller routing to RoyalWheels Service (:80)</text>
  </g>
  <line x1="75" y1="67" x2="75" y2="73" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar1)"/>

  <!-- Layer 3: Application -->
  <g transform="translate(10, 74)">
    <rect width="130" height="26" rx="4" fill="url(#g3)" />
    <text x="65" y="17" fill="#fff" font-size="8.5" font-weight="700" text-anchor="middle">Application Tier</text>
    <rect x="140" y="0" width="590" height="26" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="155" y="17" fill="#0f172a" font-size="8.5" font-weight="600">Django 5.2 MTV Core</text>
    <text x="275" y="17" fill="#64748b" font-size="7.8">Gunicorn WSGI (3 workers), Vehicle Catalog, Booking Lifecycle, Expense Engine, django-prometheus</text>
  </g>
  <line x1="75" y1="100" x2="75" y2="106" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar1)"/>

  <!-- Layer 4: Integration -->
  <g transform="translate(10, 107)">
    <rect width="130" height="26" rx="4" fill="url(#g4)" />
    <text x="65" y="17" fill="#fff" font-size="8.5" font-weight="700" text-anchor="middle">Integration Tier</text>
    <rect x="140" y="0" width="590" height="26" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="155" y="17" fill="#0f172a" font-size="8.5" font-weight="600">Cloud Services</text>
    <text x="245" y="17" fill="#64748b" font-size="7.8">Razorpay API (Checkout/Webhooks), Cloudinary CDN (Vehicle & Doc Media), Google OAuth2, Gmail SMTP / SMS</text>
  </g>
  <line x1="75" y1="133" x2="75" y2="139" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar1)"/>

  <!-- Layer 5: Data Tier -->
  <g transform="translate(10, 140)">
    <rect width="130" height="26" rx="4" fill="url(#g5)" />
    <text x="65" y="17" fill="#fff" font-size="8.5" font-weight="700" text-anchor="middle">Data Tier</text>
    <rect x="140" y="0" width="590" height="26" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="155" y="17" fill="#0f172a" font-size="8.5" font-weight="600">Database & State</text>
    <text x="260" y="17" fill="#64748b" font-size="7.8">Amazon RDS PostgreSQL 16 (Private Subnet), Connection Pooling (conn_max_age=600), SQLite3 (Dev)</text>
  </g>
  <line x1="75" y1="166" x2="75" y2="172" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar1)"/>

  <!-- Layer 6: Platform Tier -->
  <g transform="translate(10, 173)">
    <rect width="130" height="24" rx="4" fill="url(#g6)" />
    <text x="65" y="16" fill="#fff" font-size="8.5" font-weight="700" text-anchor="middle">Platform & DevOps Tier</text>
    <rect x="140" y="0" width="590" height="24" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="155" y="16" fill="#0f172a" font-size="8.5" font-weight="600">Cloud Infrastructure</text>
    <text x="270" y="16" fill="#64748b" font-size="7.8">Docker Containers, Jenkins CI/CD, AWS EKS 1.30 (Managed Nodes), Terraform VPC, Prometheus & Grafana</text>
  </g>
</svg>'''

def get_fig2_svg():
    return '''<svg viewBox="0 0 740 195" width="100%" height="195" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="ar2" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>

  <!-- Step 1 -->
  <g transform="translate(10, 15)">
    <rect width="120" height="78" rx="5" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.3"/>
    <text x="60" y="18" fill="#15803d" font-size="8" font-weight="700" text-anchor="middle">1. Fleet Ingestion</text>
    <text x="60" y="34" fill="#334155" font-size="7.2" text-anchor="middle">• Partner profile check</text>
    <text x="60" y="47" fill="#334155" font-size="7.2" text-anchor="middle">• Car / Bike specs</text>
    <text x="60" y="60" fill="#334155" font-size="7.2" text-anchor="middle">• Cloudinary media</text>
    <text x="60" y="72" fill="#334155" font-size="7.2" text-anchor="middle">• Admin verification</text>
  </g>
  <line x1="130" y1="54" x2="155" y2="54" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ar2)"/>

  <!-- Step 2 -->
  <g transform="translate(160, 15)">
    <rect width="125" height="78" rx="5" fill="#eff6ff" stroke="#2563eb" stroke-width="1.3"/>
    <text x="62" y="18" fill="#1d4ed8" font-size="8" font-weight="700" text-anchor="middle">2. Dynamic Pricing</text>
    <text x="62" y="34" fill="#334155" font-size="7.2" text-anchor="middle">• Date / Hour range</text>
    <text x="62" y="47" fill="#334155" font-size="7.2" text-anchor="middle">• Duration computation</text>
    <text x="62" y="60" fill="#334155" font-size="7.2" text-anchor="middle">• Per-day / hr rates</text>
    <text x="62" y="72" fill="#334155" font-size="7.2" text-anchor="middle">• Advance calculation</text>
  </g>
  <line x1="285" y1="54" x2="310" y2="54" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ar2)"/>

  <!-- Step 3 -->
  <g transform="translate(315, 15)">
    <rect width="130" height="78" rx="5" fill="#fffbeb" stroke="#d97706" stroke-width="1.3"/>
    <text x="65" y="18" fill="#b45309" font-size="8" font-weight="700" text-anchor="middle">3. Verification Flow</text>
    <text x="65" y="34" fill="#334155" font-size="7.2" text-anchor="middle">• Driving license upload</text>
    <text x="65" y="47" fill="#334155" font-size="7.2" text-anchor="middle">• LPU Student ID check</text>
    <text x="65" y="60" fill="#334155" font-size="7.2" text-anchor="middle">• 6-Digit Email/SMS OTP</text>
    <text x="65" y="72" fill="#334155" font-size="7.2" text-anchor="middle">• Customer profile upsert</text>
  </g>
  <line x1="445" y1="54" x2="470" y2="54" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ar2)"/>

  <!-- Step 4 -->
  <g transform="translate(475, 15)">
    <rect width="125" height="78" rx="5" fill="#fdf4ff" stroke="#a855f7" stroke-width="1.3"/>
    <text x="62" y="18" fill="#7e22ce" font-size="8" font-weight="700" text-anchor="middle">4. Payment Gateway</text>
    <text x="62" y="34" fill="#334155" font-size="7.2" text-anchor="middle">• Razorpay Order API</text>
    <text x="62" y="47" fill="#334155" font-size="7.2" text-anchor="middle">• Client payment modal</text>
    <text x="62" y="60" fill="#334155" font-size="7.2" text-anchor="middle">• HMAC-SHA256 verify</text>
    <text x="62" y="72" fill="#334155" font-size="7.2" text-anchor="middle">• Advance paid record</text>
  </g>
  <line x1="600" y1="54" x2="625" y2="54" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ar2)"/>

  <!-- Step 5 -->
  <g transform="translate(630, 15)">
    <rect width="100" height="78" rx="5" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.3"/>
    <text x="50" y="18" fill="#15803d" font-size="8" font-weight="700" text-anchor="middle">5. Confirmation</text>
    <text x="50" y="34" fill="#334155" font-size="7.2" text-anchor="middle">• DB persistence</text>
    <text x="50" y="47" fill="#334155" font-size="7.2" text-anchor="middle">• Status: CONFIRMED</text>
    <text x="50" y="60" fill="#334155" font-size="7.2" text-anchor="middle">• Email confirmation</text>
    <text x="50" y="72" fill="#334155" font-size="7.2" text-anchor="middle">• Fleet unavailable</text>
  </g>

  <!-- Bottom: Operational Lifecycle Box -->
  <g transform="translate(10, 105)">
    <rect width="720" height="78" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="20" y="18" fill="#0f172a" font-size="8.5" font-weight="700">Vehicle Operational Lifecycle & Financial Engine:</text>
    
    <g transform="translate(20, 28)">
      <rect width="145" height="38" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>
      <text x="72" y="15" fill="#0f172a" font-size="7.8" font-weight="600" text-anchor="middle">Status: CONFIRMED</text>
      <text x="72" y="28" fill="#64748b" font-size="7" text-anchor="middle">Pending Pickup inspection</text>
    </g>
    <line x1="165" y1="47" x2="190" y2="47" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar2)"/>

    <g transform="translate(195, 28)">
      <rect width="145" height="38" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>
      <text x="72" y="15" fill="#0f172a" font-size="7.8" font-weight="600" text-anchor="middle">Pickup Document Check</text>
      <text x="72" y="28" fill="#64748b" font-size="7" text-anchor="middle">Physical doc & keys handed</text>
    </g>
    <line x1="340" y1="47" x2="365" y2="47" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar2)"/>

    <g transform="translate(370, 28)">
      <rect width="145" height="38" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>
      <text x="72" y="15" fill="#0f172a" font-size="7.8" font-weight="600" text-anchor="middle">Status: COMPLETED</text>
      <text x="72" y="28" fill="#64748b" font-size="7" text-anchor="middle">Returned at timestamp</text>
    </g>
    <line x1="515" y1="47" x2="540" y2="47" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar2)"/>

    <g transform="translate(545, 28)">
      <rect width="155" height="38" rx="4" fill="#f0fdf4" stroke="#16a34a" stroke-width="1"/>
      <text x="77" y="15" fill="#15803d" font-size="7.8" font-weight="600" text-anchor="middle">Expense & Profit Log</text>
      <text x="77" y="28" fill="#166534" font-size="7" text-anchor="middle">Revenue - Expense = Profit</text>
    </g>
  </g>
</svg>'''

def get_fig3_svg():
    return '''<svg viewBox="0 0 740 220" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <!-- Actors -->
  <!-- Customer -->
  <g transform="translate(30, 40)">
    <circle cx="15" cy="15" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="15" y1="25" x2="15" y2="48" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="2" y1="35" x2="28" y2="35" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="4" y2="65" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="26" y2="65" stroke="#0284c7" stroke-width="1.5"/>
    <text x="15" y="80" fill="#0f172a" font-size="8" font-weight="700" text-anchor="middle">Customer</text>
  </g>

  <!-- Partner -->
  <g transform="translate(30, 130)">
    <circle cx="15" cy="15" r="10" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
    <line x1="15" y1="25" x2="15" y2="48" stroke="#d97706" stroke-width="1.5"/>
    <line x1="2" y1="35" x2="28" y2="35" stroke="#d97706" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="4" y2="65" stroke="#d97706" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="26" y2="65" stroke="#d97706" stroke-width="1.5"/>
    <text x="15" y="80" fill="#0f172a" font-size="8" font-weight="700" text-anchor="middle">Agency Partner</text>
  </g>

  <!-- System Boundary -->
  <rect x="85" y="10" width="460" height="200" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="95" y="24" fill="#334155" font-size="8.5" font-weight="800">RoyalWheels Application System</text>

  <!-- Use cases (Customer) -->
  <g transform="translate(100, 32)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#0284c7" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Browse & Search Fleet</text>
  </g>
  <g transform="translate(100, 60)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#0284c7" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Book Vehicle & Upload Docs</text>
  </g>
  <g transform="translate(100, 88)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#0284c7" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Pay via Razorpay Gateway</text>
  </g>
  <g transform="translate(100, 116)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#0284c7" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Track Booking Status</text>
  </g>

  <!-- Use cases (Partner) -->
  <g transform="translate(240, 32)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#d97706" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Add & Manage Vehicles</text>
  </g>
  <g transform="translate(240, 60)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#d97706" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Verify Customer Documents</text>
  </g>
  <g transform="translate(240, 88)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#d97706" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Confirm & Complete Bookings</text>
  </g>
  <g transform="translate(240, 116)">
    <ellipse cx="65" cy="12" rx="55" ry="11" fill="#fff" stroke="#d97706" stroke-width="1"/>
    <text x="65" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Log Expenses & Net Profit</text>
  </g>

  <!-- Admin Use Cases -->
  <g transform="translate(380, 50)">
    <ellipse cx="75" cy="12" rx="65" ry="11" fill="#fff" stroke="#dc2626" stroke-width="1"/>
    <text x="75" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Verify Partner Profiles</text>
  </g>
  <g transform="translate(380, 95)">
    <ellipse cx="75" cy="12" rx="65" ry="11" fill="#fff" stroke="#dc2626" stroke-width="1"/>
    <text x="75" y="15" fill="#0f172a" font-size="7" text-anchor="middle">Platform Analytics & Users</text>
  </g>

  <!-- Admin Actor -->
  <g transform="translate(565, 45)">
    <circle cx="15" cy="15" r="10" fill="#fee2e2" stroke="#dc2626" stroke-width="1.5"/>
    <line x1="15" y1="25" x2="15" y2="48" stroke="#dc2626" stroke-width="1.5"/>
    <line x1="2" y1="35" x2="28" y2="35" stroke="#dc2626" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="4" y2="65" stroke="#dc2626" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="26" y2="65" stroke="#dc2626" stroke-width="1.5"/>
    <text x="15" y="80" fill="#0f172a" font-size="8" font-weight="700" text-anchor="middle">Platform Admin</text>
  </g>

  <!-- DevOps Actor -->
  <g transform="translate(565, 130)">
    <circle cx="15" cy="15" r="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.5"/>
    <line x1="15" y1="25" x2="15" y2="48" stroke="#059669" stroke-width="1.5"/>
    <line x1="2" y1="35" x2="28" y2="35" stroke="#059669" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="4" y2="65" stroke="#059669" stroke-width="1.5"/>
    <line x1="15" y1="48" x2="26" y2="65" stroke="#059669" stroke-width="1.5"/>
    <text x="15" y="80" fill="#0f172a" font-size="8" font-weight="700" text-anchor="middle">DevOps Engineer</text>
  </g>

  <!-- DevOps Operations Box -->
  <g transform="translate(635, 10)">
    <rect width="95" height="200" rx="5" fill="#f0fdf4" stroke="#059669" stroke-width="1.2"/>
    <text x="47" y="18" fill="#047857" font-size="7.5" font-weight="700" text-anchor="middle">DevOps & Cloud</text>
    <text x="47" y="42" fill="#334155" font-size="6.8" text-anchor="middle">• Jenkins CI/CD</text>
    <text x="47" y="62" fill="#334155" font-size="6.8" text-anchor="middle">• Build & ECR Push</text>
    <text x="47" y="82" fill="#334155" font-size="6.8" text-anchor="middle">• Deploy to EKS</text>
    <text x="47" y="102" fill="#334155" font-size="6.8" text-anchor="middle">• Terraform IaC</text>
    <text x="47" y="122" fill="#334155" font-size="6.8" text-anchor="middle">• Monitor Prometheus</text>
    <text x="47" y="142" fill="#334155" font-size="6.8" text-anchor="middle">• Grafana Dashboards</text>
    <text x="47" y="162" fill="#334155" font-size="6.8" text-anchor="middle">• Scale HPA (2-5)</text>
  </g>

  <!-- Lines -->
  <line x1="55" y1="65" x2="100" y2="44" stroke="#0284c7" stroke-width="1"/>
  <line x1="55" y1="65" x2="100" y2="72" stroke="#0284c7" stroke-width="1"/>
  <line x1="55" y1="65" x2="100" y2="100" stroke="#0284c7" stroke-width="1"/>
  <line x1="55" y1="155" x2="240" y2="44" stroke="#d97706" stroke-width="1"/>
  <line x1="55" y1="155" x2="240" y2="72" stroke="#d97706" stroke-width="1"/>
  <line x1="55" y1="155" x2="240" y2="100" stroke="#d97706" stroke-width="1"/>
  <line x1="55" y1="155" x2="240" y2="128" stroke="#d97706" stroke-width="1"/>
  <line x1="565" y1="70" x2="530" y2="62" stroke="#dc2626" stroke-width="1"/>
  <line x1="565" y1="70" x2="530" y2="107" stroke="#dc2626" stroke-width="1"/>
  <line x1="595" y1="155" x2="635" y2="100" stroke="#059669" stroke-width="1"/>
</svg>'''

def get_fig4_svg():
    return '''<svg viewBox="0 0 740 220" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="arSeq" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#1e293b"/>
    </marker>
    <marker id="arSeqBlue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>

  <!-- Lifeline Headers -->
  <g transform="translate(10, 10)">
    <rect width="70" height="22" rx="3" fill="#e0f2fe" stroke="#0284c7" stroke-width="1"/>
    <text x="35" y="14" fill="#0369a1" font-size="7.5" font-weight="700" text-anchor="middle">Customer</text>
  </g>
  <g transform="translate(110, 10)">
    <rect width="85" height="22" rx="3" fill="#f1f5f9" stroke="#64748b" stroke-width="1"/>
    <text x="42" y="14" fill="#334155" font-size="7.5" font-weight="700" text-anchor="middle">Web Frontend</text>
  </g>
  <g transform="translate(230, 10)">
    <rect width="90" height="22" rx="3" fill="#ede9fe" stroke="#7c3aed" stroke-width="1"/>
    <text x="45" y="14" fill="#5b21b6" font-size="7.5" font-weight="700" text-anchor="middle">Django Backend</text>
  </g>
  <g transform="translate(355, 10)">
    <rect width="85" height="22" rx="3" fill="#ecfdf5" stroke="#059669" stroke-width="1"/>
    <text x="42" y="14" fill="#065f46" font-size="7.5" font-weight="700" text-anchor="middle">Cloudinary CDN</text>
  </g>
  <g transform="translate(470, 10)">
    <rect width="90" height="22" rx="3" fill="#fdf4ff" stroke="#a855f7" stroke-width="1"/>
    <text x="45" y="14" fill="#86198f" font-size="7.5" font-weight="700" text-anchor="middle">Razorpay API</text>
  </g>
  <g transform="translate(585, 10)">
    <rect width="75" height="22" rx="3" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>
    <text x="37" y="14" fill="#92400e" font-size="7.5" font-weight="700" text-anchor="middle">PostgreSQL</text>
  </g>
  <g transform="translate(680, 10)">
    <rect width="50" height="22" rx="3" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
    <text x="25" y="14" fill="#991b1b" font-size="7.5" font-weight="700" text-anchor="middle">Metrics</text>
  </g>

  <!-- Lifeline dashed lines -->
  <line x1="45" y1="32" x2="45" y2="210" stroke="#cbd5e1" stroke-dasharray="3,3"/>
  <line x1="152" y1="32" x2="152" y2="210" stroke="#cbd5e1" stroke-dasharray="3,3"/>
  <line x1="275" y1="32" x2="275" y2="210" stroke="#cbd5e1" stroke-dasharray="3,3"/>
  <line x1="397" y1="32" x2="397" y2="210" stroke="#cbd5e1" stroke-dasharray="3,3"/>
  <line x1="515" y1="32" x2="515" y2="210" stroke="#cbd5e1" stroke-dasharray="3,3"/>
  <line x1="622" y1="32" x2="622" y2="210" stroke="#cbd5e1" stroke-dasharray="3,3"/>
  <line x1="705" y1="32" x2="705" y2="210" stroke="#cbd5e1" stroke-dasharray="3,3"/>

  <!-- Messages -->
  <!-- 1. Select vehicle & dates -->
  <line x1="45" y1="46" x2="152" y2="46" stroke="#1e293b" stroke-width="1.2" marker-end="url(#arSeq)"/>
  <text x="98" y="42" fill="#0f172a" font-size="6.8" text-anchor="middle">1. Select vehicle, dates, upload docs</text>

  <!-- 2. POST create booking -->
  <line x1="152" y1="62" x2="275" y2="62" stroke="#1e293b" stroke-width="1.2" marker-end="url(#arSeq)"/>
  <text x="213" y="58" fill="#0f172a" font-size="6.8" text-anchor="middle">2. POST /api/bookings/create/</text>

  <!-- 3. Upload license/ID docs to Cloudinary -->
  <line x1="275" y1="78" x2="397" y2="78" stroke="#059669" stroke-width="1.2" marker-end="url(#arSeq)"/>
  <text x="336" y="74" fill="#059669" font-size="6.8" text-anchor="middle">3. Upload media (Cloudinary)</text>

  <!-- 4. Cloudinary doc URL -->
  <line x1="397" y1="92" x2="275" y2="92" stroke="#059669" stroke-dasharray="2,2" stroke-width="1" marker-end="url(#arSeq)"/>
  <text x="336" y="88" fill="#059669" font-size="6.8" text-anchor="middle">4. Return secure media URLs</text>

  <!-- 5. Create Razorpay order -->
  <line x1="275" y1="108" x2="515" y2="108" stroke="#a855f7" stroke-width="1.2" marker-end="url(#arSeq)"/>
  <text x="395" y="104" fill="#7e22ce" font-size="6.8" text-anchor="middle">5. Create order (amount, currency INR)</text>

  <!-- 6. Return order_id -->
  <line x1="515" y1="122" x2="275" y2="122" stroke="#a855f7" stroke-dasharray="2,2" stroke-width="1" marker-end="url(#arSeq)"/>
  <text x="395" y="118" fill="#7e22ce" font-size="6.8" text-anchor="middle">6. order_id & keys</text>

  <!-- 7. Return to Web for Checkout Modal -->
  <line x1="275" y1="136" x2="152" y2="136" stroke="#1e293b" stroke-dasharray="2,2" stroke-width="1" marker-end="url(#arSeq)"/>
  <text x="213" y="132" fill="#0f172a" font-size="6.8" text-anchor="middle">7. Launch Razorpay Checkout Modal</text>

  <!-- 8. Payment authorization by user -->
  <line x1="45" y1="150" x2="152" y2="150" stroke="#2563eb" stroke-width="1.2" marker-end="url(#arSeqBlue)"/>
  <text x="98" y="146" fill="#1d4ed8" font-size="6.8" text-anchor="middle">8. User approves UPI / Card</text>

  <!-- 9. POST verify payment -->
  <line x1="152" y1="165" x2="275" y2="165" stroke="#2563eb" stroke-width="1.2" marker-end="url(#arSeqBlue)"/>
  <text x="213" y="161" fill="#1d4ed8" font-size="6.8" text-anchor="middle">9. POST /api/payments/razorpay/verify/</text>

  <!-- 10. DB persist -->
  <line x1="275" y1="180" x2="622" y2="180" stroke="#d97706" stroke-width="1.2" marker-end="url(#arSeq)"/>
  <text x="448" y="176" fill="#92400e" font-size="6.8" text-anchor="middle">10. INSERT Booking, status=CONFIRMED, payment_status=PAID</text>

  <!-- 11. Metrics instrumentation -->
  <line x1="275" y1="195" x2="705" y2="195" stroke="#dc2626" stroke-width="1.2" marker-end="url(#arSeq)"/>
  <text x="490" y="191" fill="#991b1b" font-size="6.8" text-anchor="middle">11. Increment django_http_requests_total, latency histogram</text>

  <!-- 12. Success response to user -->
  <line x1="275" y1="208" x2="45" y2="208" stroke="#16a34a" stroke-dasharray="2,2" stroke-width="1.2" marker-end="url(#arSeq)"/>
  <text x="160" y="204" fill="#15803d" font-size="6.8" text-anchor="middle">12. Booking confirmed: Order ID, PDF receipt, SMS/Email sent</text>
</svg>'''

def get_fig5_svg():
    return '''<svg viewBox="0 0 740 220" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <!-- Presentation Box -->
  <g transform="translate(10, 10)">
    <rect width="160" height="200" rx="5" fill="#f8fafc" stroke="#3b82f6" stroke-width="1.3"/>
    <text x="80" y="18" fill="#1e40af" font-size="8.5" font-weight="700" text-anchor="middle">Presentation Layer</text>
    <rect x="15" y="30" width="130" height="32" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="80" y="45" fill="#0f172a" font-size="7.5" font-weight="600" text-anchor="middle">HTML5 / CSS3 SPA Views</text>
    <text x="80" y="55" fill="#64748b" font-size="6.5" text-anchor="middle">Car, Bike, Search, Profile</text>

    <rect x="15" y="70" width="130" height="32" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="80" y="85" fill="#0f172a" font-size="7.5" font-weight="600" text-anchor="middle">Partner / Admin UI</text>
    <text x="80" y="95" fill="#64748b" font-size="6.5" text-anchor="middle">Fleet & Expense Dashboards</text>

    <rect x="15" y="110" width="130" height="32" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="80" y="125" fill="#0f172a" font-size="7.5" font-weight="600" text-anchor="middle">WhiteNoise Engine</text>
    <text x="80" y="135" fill="#64748b" font-size="6.5" text-anchor="middle">Static asset gzip compression</text>

    <rect x="15" y="150" width="130" height="32" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="80" y="165" fill="#0f172a" font-size="7.5" font-weight="600" text-anchor="middle">Client Auth Modals</text>
    <text x="80" y="175" fill="#64748b" font-size="6.5" text-anchor="middle">Google GIS & OTP Popups</text>
  </g>

  <!-- Connect Presentation to Backend -->
  <line x1="170" y1="110" x2="200" y2="110" stroke="#64748b" stroke-width="1.5"/>

  <!-- Application Backend Box -->
  <g transform="translate(200, 10)">
    <rect width="270" height="200" rx="5" fill="#f8fafc" stroke="#6366f1" stroke-width="1.3"/>
    <text x="135" y="18" fill="#4338ca" font-size="8.5" font-weight="700" text-anchor="middle">Application Layer (Django 5.2 MTV Core)</text>

    <!-- Sub-components -->
    <rect x="15" y="28" width="115" height="34" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="72" y="43" fill="#0f172a" font-size="7.2" font-weight="600" text-anchor="middle">Vehicle Manager</text>
    <text x="72" y="54" fill="#64748b" font-size="6.5" text-anchor="middle">CRUD, status, pricing</text>

    <rect x="140" y="28" width="115" height="34" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="197" y="43" fill="#0f172a" font-size="7.2" font-weight="600" text-anchor="middle">Booking Engine</text>
    <text x="197" y="54" fill="#64748b" font-size="6.5" text-anchor="middle">Lifecycle & date calculation</text>

    <rect x="15" y="68" width="115" height="34" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="72" y="83" fill="#0f172a" font-size="7.2" font-weight="600" text-anchor="middle">Verification & Docs</text>
    <text x="72" y="94" fill="#64748b" font-size="6.5" text-anchor="middle">License & student ID check</text>

    <rect x="140" y="68" width="115" height="34" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="197" y="83" fill="#0f172a" font-size="7.2" font-weight="600" text-anchor="middle">Expense & Revenue</text>
    <text x="197" y="94" fill="#64748b" font-size="6.5" text-anchor="middle">Profit aggregation, bills</text>

    <rect x="15" y="108" width="115" height="34" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="72" y="123" fill="#0f172a" font-size="7.2" font-weight="600" text-anchor="middle">Auth & OTP Service</text>
    <text x="72" y="134" fill="#64748b" font-size="6.5" text-anchor="middle">PBKDF2, Email/SMS OTP</text>

    <rect x="140" y="108" width="115" height="34" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="197" y="123" fill="#0f172a" font-size="7.2" font-weight="600" text-anchor="middle">Razorpay Integration</text>
    <text x="197" y="134" fill="#64748b" font-size="6.5" text-anchor="middle">HMAC verification, webhooks</text>

    <rect x="15" y="148" width="240" height="42" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="135" y="164" fill="#1d4ed8" font-size="7.5" font-weight="700" text-anchor="middle">Prometheus Middleware & Endpoints</text>
    <text x="135" y="178" fill="#64748b" font-size="6.8" text-anchor="middle">PrometheusBefore/AfterMiddleware, /metrics, /healthz/</text>
  </g>

  <!-- Connect Backend to Data & External -->
  <line x1="470" y1="60" x2="500" y2="60" stroke="#64748b" stroke-width="1.5"/>
  <line x1="470" y1="150" x2="500" y2="150" stroke="#64748b" stroke-width="1.5"/>

  <!-- Data Tier Box -->
  <g transform="translate(500, 10)">
    <rect width="110" height="95" rx="5" fill="#f8fafc" stroke="#f59e0b" stroke-width="1.3"/>
    <text x="55" y="18" fill="#b45309" font-size="8.5" font-weight="700" text-anchor="middle">Data Tier</text>
    <rect x="10" y="28" width="90" height="28" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="42" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">PostgreSQL 16</text>
    <text x="55" y="51" fill="#64748b" font-size="6" text-anchor="middle">AWS RDS (Private)</text>

    <rect x="10" y="60" width="90" height="28" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="74" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">SQLite 3 (Dev)</text>
    <text x="55" y="83" fill="#64748b" font-size="6" text-anchor="middle">Local fallback</text>
  </g>

  <!-- External Services Box -->
  <g transform="translate(500, 115)">
    <rect width="110" height="95" rx="5" fill="#f8fafc" stroke="#0d9488" stroke-width="1.3"/>
    <text x="55" y="18" fill="#0f766e" font-size="8.5" font-weight="700" text-anchor="middle">External APIs</text>
    <rect x="10" y="26" width="90" height="28" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="40" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">Cloudinary CDN</text>
    <text x="55" y="49" fill="#64748b" font-size="6" text-anchor="middle">Media Storage</text>

    <rect x="10" y="58" width="90" height="28" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="72" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">Razorpay API</text>
    <text x="55" y="81" fill="#64748b" font-size="6" text-anchor="middle">Payment processing</text>
  </g>

  <!-- DevOps Chain Box -->
  <g transform="translate(620, 10)">
    <rect width="110" height="200" rx="5" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.3"/>
    <text x="55" y="18" fill="#15803d" font-size="8.5" font-weight="700" text-anchor="middle">DevOps Chain</text>

    <rect x="10" y="26" width="90" height="24" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="41" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">GitHub SCM</text>

    <rect x="10" y="54" width="90" height="24" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="69" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Jenkins CI/CD</text>

    <rect x="10" y="82" width="90" height="24" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="97" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Docker & ECR</text>

    <rect x="10" y="110" width="90" height="24" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="125" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Amazon EKS</text>

    <rect x="10" y="138" width="90" height="24" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="153" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Terraform IaC</text>

    <rect x="10" y="166" width="90" height="24" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="1"/>
    <text x="55" y="181" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Prometheus/Grafana</text>
  </g>
</svg>'''

def get_fig6_svg():
    return '''<svg viewBox="0 0 740 220" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <!-- Class OwnerProfile -->
  <g transform="translate(10, 10)">
    <rect width="135" height="90" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="1"/>
    <rect width="135" height="18" fill="#e2e8f0"/>
    <text x="67" y="13" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">OwnerProfile</text>
    <text x="8" y="30" fill="#334155" font-size="6.5">+ user: OneToOneField</text>
    <text x="8" y="40" fill="#334155" font-size="6.5">+ business_name: CharField</text>
    <text x="8" y="50" fill="#334155" font-size="6.5">+ phone_number: CharField</text>
    <text x="8" y="60" fill="#334155" font-size="6.5">+ is_verified: Boolean</text>
    <line x1="0" y1="65" x2="135" y2="65" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="8" y="76" fill="#0f766e" font-size="6.5">+ total_revenue(): Decimal</text>
    <text x="8" y="85" fill="#0f766e" font-size="6.5">+ total_profit(): Decimal</text>
  </g>

  <!-- Class Vehicle -->
  <g transform="translate(170, 10)">
    <rect width="145" height="110" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="1"/>
    <rect width="145" height="18" fill="#e2e8f0"/>
    <text x="72" y="13" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">Vehicle</text>
    <text x="8" y="30" fill="#334155" font-size="6.5">+ owner: ForeignKey(Owner)</text>
    <text x="8" y="40" fill="#334155" font-size="6.5">+ category: car | bike</text>
    <text x="8" y="50" fill="#334155" font-size="6.5">+ brand: CharField</text>
    <text x="8" y="60" fill="#334155" font-size="6.5">+ model_year: Integer</text>
    <text x="8" y="70" fill="#334155" font-size="6.5">+ registration_num: CharField</text>
    <text x="8" y="80" fill="#334155" font-size="6.5">+ rent_per_day: Decimal</text>
    <text x="8" y="90" fill="#334155" font-size="6.5">+ is_available: Boolean</text>
    <line x1="0" y1="94" x2="145" y2="94" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="8" y="104" fill="#0f766e" font-size="6.5">+ __str__(): String</text>
  </g>

  <!-- Class VehicleImage -->
  <g transform="translate(170, 130)">
    <rect width="145" height="75" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="1"/>
    <rect width="145" height="18" fill="#e2e8f0"/>
    <text x="72" y="13" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">VehicleImage</text>
    <text x="8" y="32" fill="#334155" font-size="6.5">+ vehicle: ForeignKey(Vehicle)</text>
    <text x="8" y="44" fill="#334155" font-size="6.5">+ image: FileField / Cloudinary</text>
    <text x="8" y="56" fill="#334155" font-size="6.5">+ caption: CharField</text>
    <line x1="0" y1="60" x2="145" y2="60" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="8" y="70" fill="#0f766e" font-size="6.5">+ __str__(): String</text>
  </g>

  <!-- Class Booking -->
  <g transform="translate(340, 10)">
    <rect width="165" height="135" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="1"/>
    <rect width="165" height="18" fill="#e2e8f0"/>
    <text x="82" y="13" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">Booking</text>
    <text x="8" y="30" fill="#334155" font-size="6.5">+ customer_name: CharField</text>
    <text x="8" y="40" fill="#334155" font-size="6.5">+ customer_phone, email</text>
    <text x="8" y="50" fill="#334155" font-size="6.5">+ vehicle: ForeignKey(Vehicle)</text>
    <text x="8" y="60" fill="#334155" font-size="6.5">+ start_date, end_date: Date</text>
    <text x="8" y="70" fill="#334155" font-size="6.5">+ total_price, advance_paid</text>
    <text x="8" y="80" fill="#334155" font-size="6.5">+ payment_status: PENDING/PAID</text>
    <text x="8" y="90" fill="#334155" font-size="6.5">+ razorpay_order_id, payment_id</text>
    <text x="8" y="100" fill="#334155" font-size="6.5">+ status: PENDING/CONFIRMED/etc</text>
    <line x1="0" y1="105" x2="165" y2="105" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="8" y="116" fill="#0f766e" font-size="6.5">+ duration_days(): Integer</text>
    <text x="8" y="126" fill="#0f766e" font-size="6.5">+ mark_completed(): Void</text>
  </g>

  <!-- Class CustomerProfile -->
  <g transform="translate(340, 155)">
    <rect width="165" height="60" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="1"/>
    <rect width="165" height="16" fill="#e2e8f0"/>
    <text x="82" y="12" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">CustomerProfile</text>
    <text x="8" y="28" fill="#334155" font-size="6.5">+ email (unique), phone, age</text>
    <text x="8" y="38" fill="#334155" font-size="6.5">+ driving_license_doc_url</text>
    <text x="8" y="48" fill="#334155" font-size="6.5">+ student_id_doc_url, lpu_id</text>
  </g>

  <!-- Class Expense -->
  <g transform="translate(10, 115)">
    <rect width="135" height="70" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="1"/>
    <rect width="135" height="18" fill="#e2e8f0"/>
    <text x="67" y="13" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">Expense</text>
    <text x="8" y="32" fill="#334155" font-size="6.5">+ owner: ForeignKey(Owner)</text>
    <text x="8" y="44" fill="#334155" font-size="6.5">+ title: CharField</text>
    <text x="8" y="56" fill="#334155" font-size="6.5">+ amount: Decimal</text>
    <text x="8" y="66" fill="#334155" font-size="6.5">+ spent_on: Date</text>
  </g>

  <!-- DevOps Infrastructure Model Box -->
  <g transform="translate(525, 10)">
    <rect width="205" height="200" rx="4" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.2"/>
    <text x="102" y="18" fill="#15803d" font-size="8" font-weight="700" text-anchor="middle">DevOps Infrastructure Entities</text>

    <g transform="translate(10, 28)">
      <rect width="185" height="36" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="92" y="14" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">KubernetesDeployment</text>
      <text x="8" y="26" fill="#64748b" font-size="6">name="royalwheels-web", replicas=2..5</text>
    </g>

    <g transform="translate(10, 70)">
      <rect width="185" height="36" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="92" y="14" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">HorizontalPodAutoscaler</text>
      <text x="8" y="26" fill="#64748b" font-size="6">targetCPU=70%, minReplicas=2, max=5</text>
    </g>

    <g transform="translate(10, 112)">
      <rect width="185" height="36" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="92" y="14" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">TerraformVPC</text>
      <text x="8" y="26" fill="#64748b" font-size="6">cidr="10.40.0.0/16", public+private subnets</text>
    </g>

    <g transform="translate(10, 154)">
      <rect width="185" height="36" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="92" y="14" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">PrometheusExporter</text>
      <text x="8" y="26" fill="#64748b" font-size="6">django_http_requests, django_db_execute</text>
    </g>
  </g>

  <!-- Connectors -->
  <line x1="145" y1="55" x2="170" y2="55" stroke="#475569" stroke-width="1"/>
  <line x1="242" y1="120" x2="242" y2="130" stroke="#475569" stroke-width="1"/>
  <line x1="315" y1="55" x2="340" y2="55" stroke="#475569" stroke-width="1"/>
  <line x1="77" y1="100" x2="77" y2="115" stroke="#475569" stroke-width="1"/>
</svg>'''

def get_fig7_svg():
    return '''<svg viewBox="0 0 740 215" width="100%" height="215" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="ar7" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>

  <!-- Left: (a) Swimlane Activity Diagram -->
  <g transform="translate(10, 10)">
    <rect width="365" height="195" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="182" y="16" fill="#0f172a" font-size="8" font-weight="700" text-anchor="middle">(a) Swimlane Activity: Booking & Verification</text>

    <!-- Swimlane Columns -->
    <line x1="10" y1="22" x2="375" y2="22" stroke="#cbd5e1" stroke-width="1"/>
    <line x1="100" y1="22" x2="100" y2="205" stroke="#e2e8f0" stroke-width="1"/>
    <line x1="190" y1="22" x2="190" y2="205" stroke="#e2e8f0" stroke-width="1"/>
    <line x1="280" y1="22" x2="280" y2="205" stroke="#e2e8f0" stroke-width="1"/>

    <!-- Lane Headers -->
    <text x="55" y="32" fill="#64748b" font-size="6.8" font-weight="600" text-anchor="middle">Customer</text>
    <text x="145" y="32" fill="#64748b" font-size="6.8" font-weight="600" text-anchor="middle">Rental Partner</text>
    <text x="235" y="32" fill="#64748b" font-size="6.8" font-weight="600" text-anchor="middle">Backend API</text>
    <text x="325" y="32" fill="#64748b" font-size="6.8" font-weight="600" text-anchor="middle">Razorpay</text>

    <!-- Steps -->
    <circle cx="55" cy="45" r="5" fill="#0f172a"/>
    <line x1="55" y1="50" x2="55" y2="60" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="18" y="60" width="74" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="55" y="74" fill="#0f172a" font-size="6.2" text-anchor="middle">Submit Booking</text>
    <line x1="92" y1="71" x2="198" y2="71" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="200" y="60" width="70" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="235" y="74" fill="#0f172a" font-size="6.2" text-anchor="middle">Validate & Price</text>
    <line x1="270" y1="71" x2="288" y2="71" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="290" y="60" width="70" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="325" y="74" fill="#0f172a" font-size="6.2" text-anchor="middle">Create Order</text>
    <line x1="325" y1="82" x2="55" y2="100" stroke="#475569" stroke-dasharray="2,2" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="18" y="98" width="74" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="55" y="112" fill="#0f172a" font-size="6.2" text-anchor="middle">Pay Advance</text>
    <line x1="92" y1="109" x2="198" y2="109" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="200" y="98" width="70" height="22" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="0.8"/>
    <text x="235" y="112" fill="#15803d" font-size="6.2" font-weight="600" text-anchor="middle">CONFIRMED</text>
    <line x1="200" y1="109" x2="182" y2="109" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="108" y="98" width="74" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="145" y="112" fill="#0f172a" font-size="6.2" text-anchor="middle">Verify Docs / Keys</text>
    <line x1="145" y1="120" x2="145" y2="135" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="108" y="136" width="74" height="22" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="0.8"/>
    <text x="145" y="150" fill="#1d4ed8" font-size="6.2" font-weight="600" text-anchor="middle">COMPLETED</text>
    <line x1="145" y1="158" x2="145" y2="170" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

    <rect x="108" y="171" width="74" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="145" y="185" fill="#0f172a" font-size="6.2" text-anchor="middle">Log Profit/Exp</text>
  </g>

  <!-- Right: (b) State Machine Diagrams -->
  <g transform="translate(390, 10)">
    <rect width="340" height="195" rx="4" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
    <text x="170" y="16" fill="#0f172a" font-size="8" font-weight="700" text-anchor="middle">(b) State Machines: Booking & CI/CD Pipeline</text>

    <!-- Booking State Machine -->
    <text x="15" y="32" fill="#334155" font-size="7.2" font-weight="700">1. Booking State Transitions</text>
    <g transform="translate(15, 40)">
      <circle cx="8" cy="14" r="6" fill="#0f172a"/>
      <line x1="14" y1="14" x2="35" y2="14" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

      <rect x="38" y="4" width="55" height="20" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="65" y="17" fill="#0f172a" font-size="6.5" text-anchor="middle">PENDING</text>
      <line x1="93" y1="14" x2="118" y2="14" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

      <rect x="120" y="4" width="65" height="20" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="0.8"/>
      <text x="152" y="17" fill="#1d4ed8" font-size="6.5" font-weight="600" text-anchor="middle">CONFIRMED</text>
      <line x1="185" y1="14" x2="210" y2="14" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

      <rect x="212" y="4" width="65" height="20" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="0.8"/>
      <text x="244" y="17" fill="#15803d" font-size="6.5" font-weight="600" text-anchor="middle">COMPLETED</text>

      <!-- Cancelled branch -->
      <line x1="65" y1="24" x2="65" y2="38" stroke="#dc2626" stroke-width="1" marker-end="url(#ar7)"/>
      <rect x="38" y="39" width="55" height="18" rx="3" fill="#fee2e2" stroke="#dc2626" stroke-width="0.8"/>
      <text x="65" y="51" fill="#991b1b" font-size="6.2" font-weight="600" text-anchor="middle">CANCELLED</text>
    </g>

    <!-- CI/CD State Machine -->
    <text x="15" y="118" fill="#334155" font-size="7.2" font-weight="700">2. Jenkins CI/CD Deployment Lifecycle</text>
    <g transform="translate(15, 128)">
      <rect x="0" y="4" width="48" height="22" rx="3" fill="#fff" stroke="#64748b" stroke-width="0.8"/>
      <text x="24" y="18" fill="#0f172a" font-size="6.2" text-anchor="middle">Git Push</text>
      <line x1="48" y1="15" x2="63" y2="15" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

      <rect x="65" y="4" width="48" height="22" rx="3" fill="#fff" stroke="#64748b" stroke-width="0.8"/>
      <text x="89" y="18" fill="#0f172a" font-size="6.2" text-anchor="middle">Test Pass</text>
      <line x1="113" y1="15" x2="128" y2="15" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

      <rect x="130" y="4" width="55" height="22" rx="3" fill="#fff" stroke="#64748b" stroke-width="0.8"/>
      <text x="157" y="18" fill="#0f172a" font-size="6.2" text-anchor="middle">Build Docker</text>
      <line x1="185" y1="15" x2="200" y2="15" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

      <rect x="202" y="4" width="55" height="22" rx="3" fill="#fff" stroke="#64748b" stroke-width="0.8"/>
      <text x="229" y="18" fill="#0f172a" font-size="6.2" text-anchor="middle">ECR Push</text>
      <line x1="257" y1="15" x2="272" y2="15" stroke="#475569" stroke-width="1" marker-end="url(#ar7)"/>

      <rect x="274" y="4" width="48" height="22" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="0.8"/>
      <text x="298" y="18" fill="#15803d" font-size="6.2" font-weight="600" text-anchor="middle">EKS Rollout</text>
    </g>

    <text x="15" y="182" fill="#64748b" font-size="6.5">Fail-fast: Any stage test failure halts pipeline execution before image push.</text>
  </g>
</svg>'''

def get_fig8_svg():
    return '''<svg viewBox="0 0 740 185" width="100%" height="185" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="ar8" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>

  <!-- Step 1: Base Image -->
  <g transform="translate(15, 20)">
    <rect width="160" height="110" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>
    <rect width="160" height="22" fill="#e2e8f0"/>
    <text x="80" y="15" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">Base & Compilers (Stage 1)</text>
    <text x="10" y="38" fill="#334155" font-size="7">FROM python:3.12-slim</text>
    <text x="10" y="52" fill="#334155" font-size="7">apt-get update & install:</text>
    <text x="15" y="66" fill="#64748b" font-size="6.8">• build-essential</text>
    <text x="15" y="78" fill="#64748b" font-size="6.8">• libpq-dev (PostgreSQL C-libs)</text>
    <text x="15" y="90" fill="#64748b" font-size="6.8">• curl (healthchecks)</text>
    <text x="10" y="106" fill="#dc2626" font-size="6.8">rm -rf /var/lib/apt/lists/* (clean)</text>
  </g>
  <line x1="175" y1="75" x2="205" y2="75" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar8)"/>

  <!-- Step 2: Dependencies -->
  <g transform="translate(210, 20)">
    <rect width="160" height="110" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>
    <rect width="160" height="22" fill="#e2e8f0"/>
    <text x="80" y="15" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">Python Dependencies</text>
    <text x="10" y="38" fill="#334155" font-size="7">COPY requirements.txt /app/</text>
    <text x="10" y="52" fill="#334155" font-size="7">pip install --no-cache-dir:</text>
    <text x="15" y="66" fill="#64748b" font-size="6.8">• Django 5.2</text>
    <text x="15" y="78" fill="#64748b" font-size="6.8">• psycopg (binary) 3.2</text>
    <text x="15" y="90" fill="#64748b" font-size="6.8">• gunicorn 23.0</text>
    <text x="15" y="102" fill="#64748b" font-size="6.8">• whitenoise, cloudinary, prom</text>
  </g>
  <line x1="370" y1="75" x2="400" y2="75" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar8)"/>

  <!-- Step 3: Security & Non-root -->
  <g transform="translate(405, 20)">
    <rect width="155" height="110" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="1.2"/>
    <rect width="155" height="22" fill="#dbeafe"/>
    <text x="77" y="15" fill="#1e40af" font-size="7.5" font-weight="700" text-anchor="middle">Security & App User</text>
    <text x="10" y="38" fill="#1e293b" font-size="7">adduser appuser (UID 1000)</text>
    <text x="10" y="52" fill="#1e293b" font-size="7">chown -R appuser:appuser /app</text>
    <text x="10" y="66" fill="#1e293b" font-size="7">USER appuser (unprivileged)</text>
    <text x="10" y="80" fill="#0f766e" font-size="6.8">ENTRYPOINT ["/entrypoint.sh"]</text>
    <text x="15" y="92" fill="#64748b" font-size="6.5">• collectstatic --noinput</text>
    <text x="15" y="102" fill="#64748b" font-size="6.5">• migrate --noinput</text>
  </g>
  <line x1="560" y1="75" x2="590" y2="75" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar8)"/>

  <!-- Step 4: Final Container -->
  <g transform="translate(595, 20)">
    <rect width="130" height="110" rx="4" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.2"/>
    <rect width="130" height="22" fill="#dcfce7"/>
    <text x="65" y="15" fill="#15803d" font-size="7.5" font-weight="700" text-anchor="middle">Production Image</text>
    <text x="8" y="38" fill="#0f172a" font-size="7" font-weight="600">Gunicorn WSGI</text>
    <text x="8" y="52" fill="#64748b" font-size="6.8">3 workers x 120s timeout</text>
    <text x="8" y="66" fill="#64748b" font-size="6.8">EXPOSE 8000</text>
    <text x="8" y="80" fill="#15803d" font-size="6.8" font-weight="600">HEALTHCHECK:</text>
    <text x="8" y="92" fill="#64748b" font-size="6.2">curl -fsS /healthz/</text>
    <text x="8" y="104" fill="#64748b" font-size="6.2">30s interval, 5s timeout</text>
  </g>

  <!-- Benefits Banner -->
  <g transform="translate(15, 140)">
    <rect width="710" height="32" rx="3" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>
    <text x="20" y="20" fill="#0f172a" font-size="7.5" font-weight="600">Container Hygiene & Security Benefits:</text>
    <text x="230" y="20" fill="#64748b" font-size="7.2">Non-root execution (appuser) • Clean package caches • Layer caching • Automated static & migration bootstrap</text>
  </g>
</svg>'''

def get_fig9_svg():
    return '''<svg viewBox="0 0 740 185" width="100%" height="185" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="ar9" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>

  <!-- Outer Network Box -->
  <rect x="15" y="10" width="710" height="165" rx="5" fill="#f8fafc" stroke="#2563eb" stroke-dasharray="4,4" stroke-width="1.3"/>
  <text x="25" y="25" fill="#1d4ed8" font-size="8" font-weight="700">Docker Network: royalwheels-network (Bridge)</text>

  <!-- Web Container -->
  <g transform="translate(35, 40)">
    <rect width="180" height="110" rx="4" fill="#ffffff" stroke="#3b82f6" stroke-width="1.3"/>
    <rect width="180" height="20" fill="#eff6ff"/>
    <text x="90" y="14" fill="#1e40af" font-size="7.5" font-weight="700" text-anchor="middle">service: web</text>
    <text x="10" y="36" fill="#0f172a" font-size="7" font-weight="600">royalwheels:local (8000:8000)</text>
    <text x="10" y="50" fill="#64748b" font-size="6.8">• Django 5.2 + Gunicorn</text>
    <text x="10" y="62" fill="#64748b" font-size="6.8">• WhiteNoise static assets</text>
    <text x="10" y="74" fill="#64748b" font-size="6.8">• volume: ./backend:/app</text>
    <text x="10" y="86" fill="#64748b" font-size="6.8">• depends_on: db (healthy)</text>
    <text x="10" y="98" fill="#15803d" font-size="6.8">• healthcheck: /healthz/</text>
  </g>

  <!-- Connect Web to DB -->
  <line x1="215" y1="95" x2="265" y2="95" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar9)"/>
  <text x="240" y="88" fill="#64748b" font-size="6.5" text-anchor="middle">5432</text>

  <!-- DB Container -->
  <g transform="translate(270, 40)">
    <rect width="145" height="110" rx="4" fill="#ffffff" stroke="#f59e0b" stroke-width="1.3"/>
    <rect width="145" height="20" fill="#fef3c7"/>
    <text x="72" y="14" fill="#92400e" font-size="7.5" font-weight="700" text-anchor="middle">service: db</text>
    <text x="10" y="36" fill="#0f172a" font-size="7" font-weight="600">postgres:16-alpine</text>
    <text x="10" y="52" fill="#64748b" font-size="6.8">• POSTGRES_DB: royalwheels</text>
    <text x="10" y="66" fill="#64748b" font-size="6.8">• volume: postgres_data</text>
    <text x="10" y="80" fill="#15803d" font-size="6.8">• pg_isready healthcheck</text>
    <text x="10" y="94" fill="#64748b" font-size="6.8">• Port: 5432 (internal)</text>
  </g>

  <!-- Prometheus Container -->
  <g transform="translate(445, 40)">
    <rect width="130" height="110" rx="4" fill="#ffffff" stroke="#dc2626" stroke-width="1.3"/>
    <rect width="130" height="20" fill="#fee2e2"/>
    <text x="65" y="14" fill="#991b1b" font-size="7.5" font-weight="700" text-anchor="middle">service: prometheus</text>
    <text x="10" y="36" fill="#0f172a" font-size="7" font-weight="600">prom/prometheus:v2.54.1</text>
    <text x="10" y="52" fill="#64748b" font-size="6.8">• Host port: 9090:9090</text>
    <text x="10" y="66" fill="#64748b" font-size="6.8">• Scrapes web:8000/metrics</text>
    <text x="10" y="80" fill="#64748b" font-size="6.8">• Scrape interval: 15s</text>
    <text x="10" y="94" fill="#64748b" font-size="6.8">• volume: prometheus.yml</text>
  </g>

  <!-- Connect Web to Prom -->
  <path d="M 215 75 Q 330 25 445 75" fill="none" stroke="#dc2626" stroke-width="1.2" stroke-dasharray="3,3" marker-end="url(#ar9)"/>
  <text x="330" y="32" fill="#991b1b" font-size="6.5" text-anchor="middle">scrape /metrics (15s)</text>

  <!-- Connect Prom to Grafana -->
  <line x1="575" y1="95" x2="595" y2="95" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar9)"/>

  <!-- Grafana Container -->
  <g transform="translate(600, 40)">
    <rect width="115" height="110" rx="4" fill="#ffffff" stroke="#059669" stroke-width="1.3"/>
    <rect width="115" height="20" fill="#d1fae5"/>
    <text x="57" y="14" fill="#065f46" font-size="7.5" font-weight="700" text-anchor="middle">service: grafana</text>
    <text x="10" y="36" fill="#0f172a" font-size="7" font-weight="600">grafana:11.2.0</text>
    <text x="10" y="52" fill="#64748b" font-size="6.8">• Host port: 3000:3000</text>
    <text x="10" y="66" fill="#64748b" font-size="6.8">• Auto-provisioned</text>
    <text x="10" y="80" fill="#64748b" font-size="6.8">• 5 Custom Panels</text>
    <text x="10" y="94" fill="#64748b" font-size="6.8">• Datasource: Prom</text>
  </g>
</svg>'''

def get_fig10_svg():
    return '''<svg viewBox="0 0 740 135" width="100%" height="135" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="ar10" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>

  <!-- Top Developer & SCM Trigger -->
  <g transform="translate(10, 10)">
    <rect width="80" height="26" rx="3" fill="#f1f5f9" stroke="#64748b" stroke-width="1"/>
    <text x="40" y="17" fill="#0f172a" font-size="7.2" font-weight="600" text-anchor="middle">git push origin</text>
  </g>
  <line x1="90" y1="23" x2="115" y2="23" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar10)"/>

  <g transform="translate(120, 10)">
    <rect width="85" height="26" rx="3" fill="#e0f2fe" stroke="#0284c7" stroke-width="1"/>
    <text x="42" y="17" fill="#0369a1" font-size="7.2" font-weight="700" text-anchor="middle">GitHub Main</text>
  </g>
  <line x1="205" y1="23" x2="230" y2="23" stroke="#64748b" stroke-width="1.2" marker-end="url(#ar10)"/>

  <g transform="translate(235, 10)">
    <rect width="140" height="26" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="70" y="17" fill="#1e40af" font-size="7.2" font-weight="700" text-anchor="middle">Jenkins (SCM Trigger)</text>
  </g>

  <!-- 5 Jenkins Stages Box -->
  <g transform="translate(10, 48)">
    <rect width="720" height="75" rx="5" fill="#f8fafc" stroke="#2563eb" stroke-width="1.2"/>
    
    <!-- Stage 1 -->
    <g transform="translate(15, 12)">
      <rect width="125" height="50" rx="3" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>
      <rect width="125" height="15" fill="#f1f5f9"/>
      <text x="62" y="11" fill="#0f172a" font-size="7" font-weight="700" text-anchor="middle">1. Checkout</text>
      <text x="10" y="27" fill="#334155" font-size="6.5">checkout scm</text>
      <text x="10" y="38" fill="#64748b" font-size="6">Clone GitHub repo,</text>
      <text x="10" y="47" fill="#64748b" font-size="6">set IMAGE_TAG</text>
    </g>
    <line x1="140" y1="37" x2="155" y2="37" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar10)"/>

    <!-- Stage 2 -->
    <g transform="translate(160, 12)">
      <rect width="125" height="50" rx="3" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>
      <rect width="125" height="15" fill="#f1f5f9"/>
      <text x="62" y="11" fill="#0f172a" font-size="7" font-weight="700" text-anchor="middle">2. Install & Test</text>
      <text x="10" y="27" fill="#334155" font-size="6.5">python3 -m venv</text>
      <text x="10" y="38" fill="#64748b" font-size="6">pip install requirements</text>
      <text x="10" y="47" fill="#15803d" font-size="6">manage.py test</text>
    </g>
    <line x1="285" y1="37" x2="300" y2="37" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar10)"/>

    <!-- Stage 3 -->
    <g transform="translate(305, 12)">
      <rect width="125" height="50" rx="3" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>
      <rect width="125" height="15" fill="#f1f5f9"/>
      <text x="62" y="11" fill="#0f172a" font-size="7" font-weight="700" text-anchor="middle">3. Build Docker</text>
      <text x="10" y="27" fill="#334155" font-size="6.5">docker build -t</text>
      <text x="10" y="38" fill="#64748b" font-size="6">royalwheels:${BUILD_NUM}</text>
      <text x="10" y="47" fill="#64748b" font-size="6">Multi-stage slim image</text>
    </g>
    <line x1="430" y1="37" x2="445" y2="37" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar10)"/>

    <!-- Stage 4 -->
    <g transform="translate(450, 12)">
      <rect width="125" height="50" rx="3" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>
      <rect width="125" height="15" fill="#f1f5f9"/>
      <text x="62" y="11" fill="#0f172a" font-size="7" font-weight="700" text-anchor="middle">4. Push AWS ECR</text>
      <text x="10" y="27" fill="#334155" font-size="6.5">aws ecr get-login-pw</text>
      <text x="10" y="38" fill="#64748b" font-size="6">docker tag & push</text>
      <text x="10" y="47" fill="#64748b" font-size="6">tags: ${BUILD_NUM}, latest</text>
    </g>
    <line x1="575" y1="37" x2="590" y2="37" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar10)"/>

    <!-- Stage 5 -->
    <g transform="translate(595, 12)">
      <rect width="115" height="50" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.2"/>
      <rect width="115" height="15" fill="#dcfce7"/>
      <text x="57" y="11" fill="#15803d" font-size="7" font-weight="700" text-anchor="middle">5. Deploy to EKS</text>
      <text x="10" y="27" fill="#0f172a" font-size="6.5">update-kubeconfig</text>
      <text x="10" y="38" fill="#15803d" font-size="6">kubectl set image</text>
      <text x="10" y="47" fill="#15803d" font-size="6">rollout status (180s)</text>
    </g>
  </g>
</svg>'''

def get_fig11_svg():
    return '''<svg viewBox="0 0 740 185" width="100%" height="185" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="ar11" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>

  <!-- Cluster Boundary -->
  <rect x="15" y="10" width="710" height="165" rx="5" fill="#f8fafc" stroke="#0284c7" stroke-dasharray="4,4" stroke-width="1.3"/>
  <text x="25" y="24" fill="#0369a1" font-size="8" font-weight="700">Namespace: royalwheels (Amazon EKS v1.30)</text>

  <!-- Ingress -->
  <g transform="translate(30, 35)">
    <rect width="130" height="42" rx="3" fill="#ffffff" stroke="#2563eb" stroke-width="1.2"/>
    <text x="65" y="16" fill="#1e40af" font-size="7.5" font-weight="700" text-anchor="middle">ALB Ingress (ingress.yaml)</text>
    <text x="65" y="28" fill="#64748b" font-size="6.8" text-anchor="middle">alb.ingress.kubernetes.io/scheme</text>
    <text x="65" y="38" fill="#64748b" font-size="6.5" text-anchor="middle">SSL Redirect 443 -> royalwheels-web</text>
  </g>
  <line x1="160" y1="56" x2="190" y2="56" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar11)"/>

  <!-- Service -->
  <g transform="translate(195, 35)">
    <rect width="130" height="42" rx="3" fill="#ffffff" stroke="#2563eb" stroke-width="1.2"/>
    <text x="65" y="16" fill="#1e40af" font-size="7.5" font-weight="700" text-anchor="middle">Service: royalwheels-web</text>
    <text x="65" y="28" fill="#64748b" font-size="6.8" text-anchor="middle">Port 80 -> TargetPort 8000</text>
    <text x="65" y="38" fill="#64748b" font-size="6.5" text-anchor="middle">ClusterIP / LoadBalancer</text>
  </g>
  <line x1="325" y1="56" x2="355" y2="56" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ar11)"/>

  <!-- Deployment & Pods -->
  <g transform="translate(360, 30)">
    <rect width="210" height="135" rx="4" fill="#ffffff" stroke="#059669" stroke-width="1.2"/>
    <rect width="210" height="18" fill="#ecfdf5"/>
    <text x="105" y="13" fill="#065f46" font-size="7.5" font-weight="700" text-anchor="middle">Deployment: royalwheels-web (HPA 2..5)</text>

    <!-- Init Container -->
    <rect x="10" y="25" width="190" height="24" rx="3" fill="#f8fafc" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="105" y="36" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">initContainers: migrate</text>
    <text x="105" y="45" fill="#64748b" font-size="6" text-anchor="middle">python manage.py migrate --noinput</text>

    <!-- Main Container -->
    <rect x="10" y="54" width="190" height="72" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="1"/>
    <text x="105" y="66" fill="#15803d" font-size="7.2" font-weight="700" text-anchor="middle">containers: web (Gunicorn :8000)</text>
    <text x="15" y="80" fill="#334155" font-size="6.5">• readinessProbe: /healthz/ (15s delay)</text>
    <text x="15" y="92" fill="#334155" font-size="6.5">• livenessProbe: /healthz/ (30s delay)</text>
    <text x="15" y="104" fill="#334155" font-size="6.5">• requests: 100m CPU, 256Mi RAM</text>
    <text x="15" y="116" fill="#334155" font-size="6.5">• limits: 500m CPU, 512Mi RAM</text>
  </g>

  <!-- Connect Pods to RDS -->
  <line x1="570" y1="95" x2="600" y2="95" stroke="#f59e0b" stroke-width="1.5" marker-end="url(#ar11)"/>

  <!-- External RDS -->
  <g transform="translate(605, 55)">
    <rect width="110" height="80" rx="4" fill="#fffbeb" stroke="#d97706" stroke-width="1.2"/>
    <text x="55" y="18" fill="#b45309" font-size="7.5" font-weight="700" text-anchor="middle">AWS RDS (Private)</text>
    <text x="10" y="36" fill="#0f172a" font-size="7" font-weight="600">PostgreSQL 16</text>
    <text x="10" y="50" fill="#64748b" font-size="6.5">• db.t4g.micro</text>
    <text x="10" y="62" fill="#64748b" font-size="6.5">• Port: 5432</text>
    <text x="10" y="74" fill="#64748b" font-size="6.5">• Isolated DB subnet</text>
  </g>

  <!-- Config & Secrets -->
  <g transform="translate(30, 95)">
    <rect width="130" height="32" rx="3" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
    <text x="65" y="14" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">ConfigMap & Secret</text>
    <text x="65" y="24" fill="#64748b" font-size="6" text-anchor="middle">envFrom: royalwheels-config/secrets</text>
  </g>

  <!-- HPA -->
  <g transform="translate(195, 95)">
    <rect width="130" height="32" rx="3" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
    <text x="65" y="14" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">HPA (hpa.yaml)</text>
    <text x="65" y="24" fill="#64748b" font-size="6" text-anchor="middle">min 2, max 5, targetCPU 70%</text>
  </g>
</svg>'''

def get_fig12_svg():
    return '''<svg viewBox="0 0 740 120" width="100%" height="120" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <!-- T1 -->
  <g transform="translate(15, 10)">
    <text x="0" y="16" fill="#0f172a" font-size="7.5" font-weight="700">T1: Running v1</text>
    <rect x="80" y="4" width="36" height="20" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="98" y="17" fill="#1d4ed8" font-size="7" font-weight="600" text-anchor="middle">v1</text>
    <rect x="125" y="4" width="36" height="20" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="143" y="17" fill="#1d4ed8" font-size="7" font-weight="600" text-anchor="middle">v1</text>
    <text x="210" y="17" fill="#64748b" font-size="7">100% live user traffic routed to v1 pods</text>
  </g>

  <!-- T2 -->
  <g transform="translate(15, 36)">
    <text x="0" y="16" fill="#0f172a" font-size="7.5" font-weight="700">T2: Deploy v2 (maxSurge=1)</text>
    <rect x="80" y="4" width="36" height="20" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="98" y="17" fill="#1d4ed8" font-size="7" font-weight="600" text-anchor="middle">v1</text>
    <rect x="125" y="4" width="36" height="20" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="143" y="17" fill="#1d4ed8" font-size="7" font-weight="600" text-anchor="middle">v1</text>
    <rect x="170" y="4" width="44" height="20" rx="3" fill="#fffbeb" stroke="#d97706" stroke-width="1"/>
    <text x="192" y="17" fill="#b45309" font-size="6.5" font-weight="600" text-anchor="middle">v2 probe</text>
    <text x="230" y="17" fill="#64748b" font-size="7">New v2 pod spawned; readinessProbe checks /healthz/</text>
  </g>

  <!-- T3 -->
  <g transform="translate(15, 62)">
    <text x="0" y="16" fill="#0f172a" font-size="7.5" font-weight="700">T3: v2 passes /healthz/</text>
    <rect x="80" y="4" width="36" height="20" rx="3" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="98" y="17" fill="#1d4ed8" font-size="7" font-weight="600" text-anchor="middle">v1</text>
    <rect x="125" y="4" width="36" height="20" rx="3" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
    <text x="143" y="17" fill="#991b1b" font-size="6.5" font-weight="600" text-anchor="middle">v1 term</text>
    <rect x="170" y="4" width="36" height="20" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="1"/>
    <text x="188" y="17" fill="#15803d" font-size="7" font-weight="600" text-anchor="middle">v2</text>
    <text x="220" y="17" fill="#64748b" font-size="7">Traffic partially shifted to v2; one v1 pod gracefully terminated</text>
  </g>

  <!-- T4 -->
  <g transform="translate(15, 88)">
    <text x="0" y="16" fill="#0f172a" font-size="7.5" font-weight="700">T4: Cycle completes</text>
    <rect x="80" y="4" width="36" height="20" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="1"/>
    <text x="98" y="17" fill="#15803d" font-size="7" font-weight="600" text-anchor="middle">v2</text>
    <rect x="125" y="4" width="36" height="20" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="1"/>
    <text x="143" y="17" fill="#15803d" font-size="7" font-weight="600" text-anchor="middle">v2</text>
    <text x="210" y="17" fill="#15803d" font-size="7" font-weight="600">Zero dropped requests • 100% traffic on v2 • High availability</text>
  </g>
</svg>'''

def get_fig13_svg():
    return '''<svg viewBox="0 0 740 185" width="100%" height="185" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <!-- VPC Outer Box -->
  <rect x="15" y="10" width="520" height="165" rx="5" fill="#f8fafc" stroke="#2563eb" stroke-width="1.3"/>
  <text x="25" y="25" fill="#1e40af" font-size="8" font-weight="700">AWS Region ap-south-1 (Mumbai) — VPC: 10.40.0.0/16</text>

  <!-- Tier 1: Public Subnets -->
  <g transform="translate(25, 35)">
    <rect width="500" height="38" rx="4" fill="#eff6ff" stroke="#3b82f6" stroke-width="1"/>
    <text x="10" y="15" fill="#1d4ed8" font-size="7.2" font-weight="700">Tier 1: Public Subnets (10.40.0.0/24, 10.40.1.0/24)</text>
    <rect x="250" y="8" width="115" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="307" y="22" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Internet Gateway</text>
    <rect x="375" y="8" width="115" height="22" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="432" y="22" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">NAT Gateway + EIP</text>
  </g>

  <!-- Tier 2: Private App Subnets -->
  <g transform="translate(25, 78)">
    <rect width="500" height="42" rx="4" fill="#f0fdf4" stroke="#16a34a" stroke-width="1"/>
    <text x="10" y="15" fill="#15803d" font-size="7.2" font-weight="700">Tier 2: Private App Subnets (10.40.10.0/24, 10.40.11.0/24)</text>
    <rect x="250" y="8" width="240" height="26" rx="3" fill="#fff" stroke="#16a34a" stroke-width="0.8"/>
    <text x="370" y="20" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">Amazon EKS Node Group (t3.medium, 2..4 nodes)</text>
    <text x="370" y="30" fill="#64748b" font-size="6" text-anchor="middle">royalwheels-web pods, Prometheus & Grafana</text>
  </g>

  <!-- Tier 3: Private DB Subnets -->
  <g transform="translate(25, 125)">
    <rect width="500" height="42" rx="4" fill="#fffbeb" stroke="#d97706" stroke-width="1"/>
    <text x="10" y="15" fill="#b45309" font-size="7.2" font-weight="700">Tier 3: Private DB Subnets (Isolated Data Layer)</text>
    <rect x="250" y="8" width="240" height="26" rx="3" fill="#fff" stroke="#d97706" stroke-width="0.8"/>
    <text x="370" y="20" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">AWS RDS PostgreSQL 16 (db.t4g.micro)</text>
    <text x="370" y="30" fill="#64748b" font-size="6" text-anchor="middle">Port 5432 ingress restricted to VPC CIDR</text>
  </g>

  <!-- Right: Terraform Files & Workflow Box -->
  <g transform="translate(545, 10)">
    <rect width="180" height="165" rx="5" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>
    <text x="90" y="18" fill="#0f172a" font-size="7.8" font-weight="700" text-anchor="middle">Terraform Workflow</text>
    <text x="10" y="36" fill="#334155" font-size="7">• main.tf (252 lines)</text>
    <text x="10" y="48" fill="#334155" font-size="7">• variables.tf, outputs.tf</text>
    <text x="10" y="60" fill="#334155" font-size="7">• aws_ecr_repository</text>
    
    <g transform="translate(15, 75)">
      <rect width="150" height="18" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="75" y="12" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">1. terraform init</text>
    </g>
    <g transform="translate(15, 96)">
      <rect width="150" height="18" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="75" y="12" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">2. terraform validate</text>
    </g>
    <g transform="translate(15, 117)">
      <rect width="150" height="18" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
      <text x="75" y="12" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">3. terraform plan</text>
    </g>
    <g transform="translate(15, 138)">
      <rect width="150" height="18" rx="3" fill="#f0fdf4" stroke="#16a34a" stroke-width="0.8"/>
      <text x="75" y="12" fill="#15803d" font-size="6.8" font-weight="600" text-anchor="middle">4. terraform apply</text>
    </g>
  </g>
</svg>'''

def get_fig14_svg():
    return '''<svg viewBox="0 0 740 190" width="100%" height="190" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <!-- User / Internet -->
  <g transform="translate(10, 80)">
    <circle cx="15" cy="15" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <text x="15" y="38" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">User Browser</text>
  </g>
  <line x1="45" y1="95" x2="70" y2="95" stroke="#2563eb" stroke-width="1.5"/>

  <!-- Route 53 / ALB -->
  <g transform="translate(75, 65)">
    <rect width="85" height="60" rx="4" fill="#ffffff" stroke="#2563eb" stroke-width="1.2"/>
    <text x="42" y="16" fill="#1d4ed8" font-size="7.5" font-weight="700" text-anchor="middle">Route 53 DNS</text>
    <text x="42" y="30" fill="#64748b" font-size="6.5" text-anchor="middle">ACM SSL / TLS</text>
    <rect x="5" y="36" width="75" height="18" rx="2" fill="#eff6ff"/>
    <text x="42" y="49" fill="#1e40af" font-size="6.8" font-weight="600" text-anchor="middle">AWS ALB</text>
  </g>
  <line x1="160" y1="95" x2="190" y2="95" stroke="#2563eb" stroke-width="1.5"/>

  <!-- Target AWS VPC -->
  <g transform="translate(195, 10)">
    <rect width="365" height="170" rx="5" fill="#f8fafc" stroke="#2563eb" stroke-dasharray="4,4" stroke-width="1.3"/>
    <text x="10" y="16" fill="#1e40af" font-size="7.8" font-weight="700">Target AWS VPC (10.40.0.0/16)</text>

    <!-- Public Subnet -->
    <rect x="15" y="24" width="335" height="30" rx="3" fill="#eff6ff" stroke="#93c5fd" stroke-width="0.8"/>
    <text x="25" y="42" fill="#1d4ed8" font-size="6.8" font-weight="600">Public Subnet:</text>
    <text x="95" y="42" fill="#64748b" font-size="6.5">ALB Ingress Nodes • NAT Gateway</text>

    <!-- Private EKS Subnet -->
    <rect x="15" y="60" width="335" height="62" rx="3" fill="#f0fdf4" stroke="#86efac" stroke-width="0.8"/>
    <text x="25" y="74" fill="#15803d" font-size="6.8" font-weight="600">Amazon EKS (Private Worker Subnets):</text>
    
    <rect x="25" y="80" width="90" height="34" rx="2" fill="#fff" stroke="#16a34a" stroke-width="0.8"/>
    <text x="70" y="94" fill="#0f172a" font-size="6.5" font-weight="600" text-anchor="middle">Web Pod 1</text>
    <text x="70" y="106" fill="#64748b" font-size="5.8" text-anchor="middle">Gunicorn 3w</text>

    <rect x="125" y="80" width="90" height="34" rx="2" fill="#fff" stroke="#16a34a" stroke-width="0.8"/>
    <text x="170" y="94" fill="#0f172a" font-size="6.5" font-weight="600" text-anchor="middle">Web Pod 2</text>
    <text x="170" y="106" fill="#64748b" font-size="5.8" text-anchor="middle">Gunicorn 3w</text>

    <rect x="225" y="80" width="115" height="34" rx="2" fill="#fff" stroke="#16a34a" stroke-width="0.8"/>
    <text x="282" y="94" fill="#0f172a" font-size="6.5" font-weight="600" text-anchor="middle">Prometheus / Grafana</text>
    <text x="282" y="106" fill="#64748b" font-size="5.8" text-anchor="middle">Monitoring Pods</text>

    <!-- Private DB Subnet -->
    <rect x="15" y="128" width="335" height="32" rx="3" fill="#fffbeb" stroke="#fde68a" stroke-width="0.8"/>
    <text x="25" y="148" fill="#b45309" font-size="6.8" font-weight="600">Private DB Subnet:</text>
    <text x="125" y="148" fill="#0f172a" font-size="6.5" font-weight="600">AWS RDS PostgreSQL 16</text>
    <text x="245" y="148" fill="#64748b" font-size="6.5">(db.t4g.micro, Port 5432)</text>
  </g>

  <!-- Connect VPC to Cloud Services -->
  <line x1="560" y1="95" x2="585" y2="95" stroke="#64748b" stroke-width="1.2"/>

  <!-- External Cloud & CI/CD Box -->
  <g transform="translate(590, 10)">
    <rect width="140" height="170" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>
    <text x="70" y="16" fill="#0f172a" font-size="7.5" font-weight="700" text-anchor="middle">Cloud & CI/CD</text>

    <rect x="10" y="24" width="120" height="30" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="70" y="38" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Cloudinary CDN</text>
    <text x="70" y="48" fill="#64748b" font-size="5.8" text-anchor="middle">Vehicle & document media</text>

    <rect x="10" y="60" width="120" height="30" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="70" y="74" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Razorpay API</text>
    <text x="70" y="84" fill="#64748b" font-size="5.8" text-anchor="middle">Online payments & webhooks</text>

    <rect x="10" y="96" width="120" height="30" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="70" y="110" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">AWS ECR Registry</text>
    <text x="70" y="120" fill="#64748b" font-size="5.8" text-anchor="middle">Encrypted container tags</text>

    <rect x="10" y="132" width="120" height="30" rx="3" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="70" y="146" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Jenkins CI Host</text>
    <text x="70" y="156" fill="#64748b" font-size="5.8" text-anchor="middle">Automated EKS rollouts</text>
  </g>
</svg>'''

def get_fig15_svg():
    return '''<svg viewBox="0 0 740 150" width="100%" height="150" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <defs>
    <marker id="ar15" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>

  <!-- Django App -->
  <g transform="translate(15, 20)">
    <rect width="165" height="110" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="1.3"/>
    <text x="82" y="16" fill="#1e40af" font-size="7.5" font-weight="700" text-anchor="middle">Django Prometheus Exporter</text>
    <text x="10" y="35" fill="#0f172a" font-size="6.8" font-weight="600">PrometheusBefore/After Middleware</text>
    <text x="10" y="48" fill="#334155" font-size="6.5">• django_http_requests_total</text>
    <text x="10" y="60" fill="#334155" font-size="6.5">• django_http_responses_by_status</text>
    <text x="10" y="72" fill="#334155" font-size="6.5">• django_http_requests_latency</text>
    <text x="10" y="84" fill="#334155" font-size="6.5">• django_db_execute_total</text>
    <rect x="10" y="92" width="145" height="18" rx="2" fill="#ffffff" stroke="#93c5fd" stroke-width="0.8"/>
    <text x="82" y="104" fill="#1d4ed8" font-size="6.5" font-weight="700" text-anchor="middle">GET /metrics & /healthz/</text>
  </g>
  <line x1="180" y1="75" x2="225" y2="75" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ar15)"/>
  <text x="202" y="68" fill="#64748b" font-size="6.5" text-anchor="middle">pull (15s)</text>

  <!-- Prometheus TSDB -->
  <g transform="translate(230, 20)">
    <rect width="180" height="110" rx="4" fill="#fff1f2" stroke="#e11d48" stroke-width="1.3"/>
    <text x="90" y="16" fill="#be123c" font-size="7.5" font-weight="700" text-anchor="middle">Prometheus Server :9090</text>
    <text x="10" y="35" fill="#0f172a" font-size="6.8" font-weight="600">Kubernetes Pod Discovery</text>
    <text x="10" y="48" fill="#334155" font-size="6.5">• role: pod (prometheus.io/scrape)</text>
    <text x="10" y="60" fill="#334155" font-size="6.5">• 15-day TSDB data retention</text>
    <text x="10" y="72" fill="#334155" font-size="6.5">• Alert rule evaluator</text>
    <rect x="10" y="82" width="160" height="38" rx="2" fill="#ffffff" stroke="#fda4af" stroke-width="0.8"/>
    <text x="90" y="94" fill="#be123c" font-size="6.5" font-weight="700" text-anchor="middle">Active Alert Rules:</text>
    <text x="15" y="104" fill="#64748b" font-size="6">• RoyalWheelsBackendDown (1m)</text>
    <text x="15" y="114" fill="#64748b" font-size="6">• HighErrorRatio (5xx > 5%)</text>
  </g>
  <line x1="410" y1="75" x2="455" y2="75" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ar15)"/>
  <text x="432" y="68" fill="#64748b" font-size="6.5" text-anchor="middle">PromQL</text>

  <!-- Grafana 5 Dashboard Panels -->
  <g transform="translate(460, 10)">
    <rect width="265" height="130" rx="5" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.3"/>
    <text x="132" y="15" fill="#15803d" font-size="7.5" font-weight="700" text-anchor="middle">Grafana 11.2.0 (royalwheels-overview.json)</text>

    <!-- 5 Panels -->
    <rect x="10" y="24" width="118" height="28" rx="2" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="69" y="36" fill="#0f172a" font-size="6.2" font-weight="600" text-anchor="middle">1. Request Rate by Method</text>
    <text x="69" y="47" fill="#64748b" font-size="5.8" text-anchor="middle">sum(rate(django_http...))</text>

    <rect x="136" y="24" width="118" height="28" rx="2" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="195" y="36" fill="#0f172a" font-size="6.2" font-weight="600" text-anchor="middle">2. Error Ratio (4xx/5xx)</text>
    <text x="195" y="47" fill="#64748b" font-size="5.8" text-anchor="middle">5xx / total requests</text>

    <rect x="10" y="58" width="118" height="28" rx="2" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="69" y="70" fill="#0f172a" font-size="6.2" font-weight="600" text-anchor="middle">3. P95 Latency (s)</text>
    <text x="69" y="81" fill="#64748b" font-size="5.8" text-anchor="middle">histogram_quantile(0.95...)</text>

    <rect x="136" y="58" width="118" height="28" rx="2" fill="#fff" stroke="#94a3b8" stroke-width="0.8"/>
    <text x="195" y="70" fill="#0f172a" font-size="6.2" font-weight="600" text-anchor="middle">4. DB Query Rate</text>
    <text x="195" y="81" fill="#64748b" font-size="5.8" text-anchor="middle">sum(rate(django_db_execute))</text>

    <rect x="10" y="92" width="244" height="28" rx="2" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="132" y="104" fill="#1d4ed8" font-size="6.8" font-weight="700" text-anchor="middle">5. Service Availability: up{job="royalwheels"}</text>
    <text x="132" y="115" fill="#15803d" font-size="6" font-weight="600" text-anchor="middle">100% UP • Binary Heartbeat State</text>
  </g>
</svg>'''

def get_fig16_svg():
    return '''<svg viewBox="0 0 740 185" width="100%" height="185" xmlns="http://www.w3.org/2000/svg" style="font-family:'Inter',sans-serif;">
  <!-- User Browser -->
  <g transform="translate(10, 80)">
    <circle cx="15" cy="15" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <text x="15" y="38" fill="#0f172a" font-size="7" font-weight="600" text-anchor="middle">Client (HTTPS)</text>
  </g>
  <line x1="45" y1="95" x2="80" y2="95" stroke="#2563eb" stroke-width="1.5"/>

  <!-- Ingress / ALB -->
  <g transform="translate(85, 60)">
    <rect width="95" height="70" rx="4" fill="#ffffff" stroke="#2563eb" stroke-width="1.2"/>
    <text x="47" y="16" fill="#1d4ed8" font-size="7.5" font-weight="700" text-anchor="middle">AWS ALB / Ingress</text>
    <text x="47" y="30" fill="#64748b" font-size="6.5" text-anchor="middle">TLS 1.3 Termination</text>
    <text x="47" y="42" fill="#64748b" font-size="6.5" text-anchor="middle">Port 80 -> 443 redirect</text>
    <text x="47" y="58" fill="#0f172a" font-size="6.8" font-weight="600" text-anchor="middle">Host: royalwheels.*</text>
  </g>
  <line x1="180" y1="95" x2="215" y2="95" stroke="#2563eb" stroke-width="1.5"/>

  <!-- Container Runtime Node -->
  <g transform="translate(220, 10)">
    <rect width="320" height="165" rx="5" fill="#f8fafc" stroke="#16a34a" stroke-width="1.3"/>
    <text x="10" y="16" fill="#15803d" font-size="8" font-weight="700">AWS EKS Pod Runtime (Worker Node: t3.medium)</text>

    <!-- Gunicorn WSGI -->
    <rect x="15" y="26" width="290" height="42" rx="3" fill="#ffffff" stroke="#3b82f6" stroke-width="1"/>
    <text x="160" y="40" fill="#1e40af" font-size="7.5" font-weight="700" text-anchor="middle">Gunicorn WSGI (3 workers x 2 threads, port 8000)</text>
    <text x="160" y="52" fill="#64748b" font-size="6.5" text-anchor="middle">WhiteNoise compressed static handler • Security middleware</text>
    <text x="160" y="63" fill="#64748b" font-size="6.5" text-anchor="middle">Run as non-root user: appuser (UID 1000)</text>

    <!-- Django App Core -->
    <rect x="15" y="74" width="290" height="46" rx="3" fill="#ffffff" stroke="#6366f1" stroke-width="1"/>
    <text x="160" y="88" fill="#4338ca" font-size="7.5" font-weight="700" text-anchor="middle">Django 5.2 MTV Engine (app.models & views)</text>
    <text x="160" y="100" fill="#64748b" font-size="6.5" text-anchor="middle">Catalog • Bookings • Verification • Expense Management</text>
    <text x="160" y="112" fill="#64748b" font-size="6.5" text-anchor="middle">django_prometheus.middleware instrumentation</text>

    <!-- Probes -->
    <rect x="15" y="126" width="290" height="30" rx="3" fill="#f0fdf4" stroke="#86efac" stroke-width="0.8"/>
    <text x="160" y="138" fill="#15803d" font-size="6.8" font-weight="600" text-anchor="middle">Kubelet Probes: GET /healthz/ (200 OK)</text>
    <text x="160" y="149" fill="#64748b" font-size="6.2" text-anchor="middle">readinessProbe (15s delay) • livenessProbe (30s delay)</text>
  </g>

  <!-- Connect to DB & Cloud -->
  <line x1="540" y1="50" x2="575" y2="50" stroke="#f59e0b" stroke-width="1.5"/>
  <line x1="540" y1="120" x2="575" y2="120" stroke="#0d9488" stroke-width="1.5"/>

  <!-- External RDS -->
  <g transform="translate(580, 20)">
    <rect width="145" height="65" rx="4" fill="#fffbeb" stroke="#d97706" stroke-width="1.2"/>
    <text x="72" y="16" fill="#b45309" font-size="7.5" font-weight="700" text-anchor="middle">AWS RDS PostgreSQL 16</text>
    <text x="10" y="32" fill="#0f172a" font-size="6.8" font-weight="600">db.t4g.micro (Graviton2)</text>
    <text x="10" y="44" fill="#64748b" font-size="6.2">• Private DB subnet (Port 5432)</text>
    <text x="10" y="56" fill="#64748b" font-size="6.2">• conn_max_age=600 pooling</text>
  </g>

  <!-- External Cloud APIs -->
  <g transform="translate(580, 95)">
    <rect width="145" height="75" rx="4" fill="#f0fdf4" stroke="#059669" stroke-width="1.2"/>
    <text x="72" y="16" fill="#047857" font-size="7.5" font-weight="700" text-anchor="middle">Cloud Media & Payments</text>
    <text x="10" y="32" fill="#0f172a" font-size="6.8" font-weight="600">Cloudinary CDN</text>
    <text x="10" y="42" fill="#64748b" font-size="6.2">Vehicle photos, License doc URLs</text>
    <text x="10" y="56" fill="#0f172a" font-size="6.8" font-weight="600">Razorpay Gateway API</text>
    <text x="10" y="66" fill="#64748b" font-size="6.2">Order tokens & HMAC verification</text>
  </g>
</svg>'''

print("All 16 SVG diagram definitions loaded successfully.")
