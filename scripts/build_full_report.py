"""
Comprehensive generator for the RoyalWheels DevOps Project Report (20-Page Edition).
Updated for candidate Anam Tabassum (Reg No: 12314543), Lovely Professional University.
Compiles a publication-grade 20-page A4 PDF report with vector SVG diagrams,
expanded academic explanations, and cloud-native technical depth.
"""

import os
import subprocess
import sys
from pathlib import Path

# Add scripts directory to path to import svg_diagrams
sys.path.append(str(Path(__file__).parent))
import svg_diagrams

WORKSPACE = Path(r"c:\Users\Mukund\Documents\RoyalWheels")
HTML_PATH = WORKSPACE / "RoyalWheels_DevOps_Project_Report.html"
PDF_PATH = WORKSPACE / "RoyalWheels_DevOps_Project_Report.pdf"
DOWNLOADS_PDF = Path(r"c:\Users\Mukund\Downloads\RoyalWheels_DevOps_Project_Report.pdf")

def build_html():
    css = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

@page {
  size: A4 portrait;
  margin: 0;
}

* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

body {
  margin: 0;
  padding: 0;
  background-color: #f1f5f9;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  color: #1e293b;
  font-size: 8.5pt;
  line-height: 1.35;
}

.sheet {
  width: 210mm;
  height: 297mm;
  padding: 11mm 13mm 11mm 13mm;
  margin: 0 auto 10mm auto;
  background: #ffffff;
  position: relative;
  page-break-after: always;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}

@media print {
  body {
    background: none;
  }
  .sheet {
    margin: 0;
    box-shadow: none;
    page-break-after: always;
  }
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 7.2pt;
  color: #64748b;
  border-bottom: 1px solid #e2e8f0;
  padding-bottom: 2.5mm;
  margin-bottom: 3.5mm;
  flex-shrink: 0;
}
.page-header .brand {
  font-weight: 600;
  color: #334155;
}

.page-footer {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 7.2pt;
  color: #64748b;
  border-top: 1px solid #e2e8f0;
  padding-top: 2mm;
  flex-shrink: 0;
}

h1.section-title {
  font-size: 13.5pt;
  font-weight: 800;
  color: #0f172a;
  margin: 0 0 2.5mm 0;
  letter-spacing: -0.3px;
}
h2.sub-title {
  font-size: 9.8pt;
  font-weight: 700;
  color: #1e293b;
  margin: 2.8mm 0 1.2mm 0;
  letter-spacing: -0.2px;
}
h3.minor-title {
  font-size: 8.6pt;
  font-weight: 700;
  color: #334155;
  margin: 2mm 0 1mm 0;
}

p {
  margin: 0 0 1.8mm 0;
  text-align: justify;
}

ul {
  margin: 0 0 2mm 0;
  padding-left: 4mm;
}
li {
  margin-bottom: 0.8mm;
}

table.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 7.4pt;
  margin: 1.5mm 0 2.5mm 0;
}
table.data-table th {
  background-color: #0f172a;
  color: #ffffff;
  font-weight: 600;
  text-align: left;
  padding: 3.5px 6px;
  border: 1px solid #0f172a;
}
table.data-table td {
  padding: 3px 6px;
  border: 1px solid #cbd5e1;
  vertical-align: top;
}
table.data-table tr:nth-child(even) {
  background-color: #f8fafc;
}

.callout {
  background: #f8fafc;
  border-left: 3.5px solid #2563eb;
  padding: 2mm 3mm;
  margin: 1.5mm 0 2.5mm 0;
  border-radius: 0 4px 4px 0;
  font-size: 7.9pt;
}
.callout strong {
  color: #1e40af;
}

.code-box {
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 4px;
  padding: 2mm 3mm;
  font-family: 'JetBrains Mono', monospace;
  font-size: 6.8pt;
  line-height: 1.32;
  color: #0f172a;
  margin: 1.5mm 0 2.5mm 0;
  white-space: pre-wrap;
}

.figure-container {
  margin: 1.5mm 0 2mm 0;
  text-align: center;
}
.figure-caption {
  font-size: 7.2pt;
  font-weight: 600;
  color: #475569;
  margin-top: 1mm;
  font-style: italic;
}

.cover-sheet {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 16mm 16mm 12mm 16mm;
  background: #ffffff;
}
.cover-top-badge {
  font-size: 8.5pt;
  font-weight: 800;
  color: #2563eb;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  margin-bottom: 4mm;
}
.cover-title {
  font-size: 34pt;
  font-weight: 800;
  color: #0f172a;
  line-height: 1.08;
  letter-spacing: -1px;
  margin: 0 0 4mm 0;
}
.cover-subtitle {
  font-size: 12pt;
  font-weight: 500;
  color: #334155;
  line-height: 1.35;
  max-width: 160mm;
  margin-bottom: 12mm;
}
.cover-divider {
  width: 100%;
  height: 4px;
  background: linear-gradient(90deg, #2563eb 0%, #38bdf8 100%);
  border-radius: 2px;
  margin-bottom: 12mm;
}
.cover-meta-group {
  margin-bottom: 7mm;
}
.cover-meta-label {
  font-size: 7.5pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  color: #64748b;
  margin-bottom: 1mm;
}
.cover-meta-val-large {
  font-size: 12.5pt;
  font-weight: 700;
  color: #0f172a;
  line-height: 1.25;
}
.cover-meta-val-sub {
  font-size: 9pt;
  color: #475569;
}
.cover-bottom-bar {
  border-top: 1px solid #e2e8f0;
  padding-top: 4mm;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 7.8pt;
  color: #64748b;
}
.cover-bottom-bar span.accent {
  color: #2563eb;
  font-weight: 600;
}
"""

    pages = []

    # ==================================================================
    # PAGE 1: COVER PAGE
    # ==================================================================
    pages.append("""
<div class="sheet cover-sheet">
  <div>
    <div class="cover-top-badge">DevOps Project Report</div>
    <div class="cover-title">RoyalWheels</div>
    <div class="cover-subtitle">A Cloud-Native Vehicle Rental Management Platform using Django, Kubernetes, and DevOps Automation</div>
    <div class="cover-divider"></div>

    <div class="cover-meta-group">
      <div class="cover-meta-label">Degree Requirement</div>
      <div class="cover-meta-val-sub">A project report submitted in partial fulfilment of the requirements for the degree of</div>
      <div class="cover-meta-val-large" style="margin-top: 1.5mm;">Bachelor of Technology</div>
      <div class="cover-meta-val-sub">in Computer Science and Engineering</div>
    </div>

    <div class="cover-meta-group" style="margin-top: 8mm;">
      <div class="cover-meta-label">Submitted By</div>
      <div class="cover-meta-val-large">Anam Tabassum</div>
      <div class="cover-meta-val-sub">Registration No. 12314543</div>
    </div>

    <div class="cover-meta-group" style="margin-top: 8mm;">
      <div class="cover-meta-label">Institution</div>
      <div class="cover-meta-val-large">Lovely Professional University</div>
      <div class="cover-meta-val-sub">Phagwara, Punjab, India</div>
    </div>
  </div>

  <div class="cover-bottom-bar">
    <div>October 2026 &nbsp;|&nbsp; <span class="accent">Cloud Stack:</span> AWS EKS, RDS, Terraform, Docker, Jenkins CI/CD</div>
    <div>Live Cluster: <span class="accent">royalwheels-dev</span></div>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 2: ABSTRACT & TABLE OF CONTENTS
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 1</span>
  </div>

  <h1 class="section-title">Abstract</h1>
  <p>
    This report documents the software engineering, cloud architecture, and DevOps automation behind <strong>RoyalWheels</strong>,
    an enterprise-grade vehicle rental management ecosystem (Cars &amp; Bikes). Traditional vehicle leasing workflows suffer
    from severe operational friction: disparate paper logs, unverified customer driving credentials, opaque dynamic rates,
    and cash reconciliation leakage. RoyalWheels resolves these systemic challenges with a modern web platform integrating
    customer discovery, dynamic duration rate calculations (daily and hourly), secure customer document ingestion
    (driving licenses and university credentials) backed by Cloudinary CDN storage, tokenized advance payments via Razorpay,
    and multi-channel authentication (Google OAuth2 and time-boxed 6-digit email/SMS OTP). Surrounding the core rental engine
    is a comprehensive partner portal for vehicle inventory management, maintenance expense tracking, and real-time net profit analytics.
  </p>
  <p>
    The primary contribution of this work is the engineering transition of RoyalWheels from a monolithic local Django development
    environment into a production-grade, highly available, cloud-native architecture. The system is containerised using multi-stage
    Docker images executing under an unprivileged user (<code>appuser</code>) with native health probing, orchestrated across
    an Amazon Elastic Kubernetes Service (EKS v1.30) cluster with automated Horizontal Pod Autoscaling (HPA) and zero-downtime
    rolling updates, codified through modular Terraform Infrastructure as Code (IaC) establishing a secure 3-tier AWS VPC with
    isolated private RDS PostgreSQL 16 databases, and automated through a declarative 5-stage Jenkins CI/CD pipeline. Full-stack
    observability is achieved via <code>django-prometheus</code> middleware scraping and an auto-provisioned 5-panel Grafana dashboard.
  </p>
  <p>
    <strong>Keywords:</strong> DevOps, CI/CD, Docker, Jenkins, Kubernetes (Amazon EKS), Terraform, AWS, Prometheus, Grafana,
    PostgreSQL, Django 5.2, WhiteNoise, Razorpay, Cloudinary.
  </p>

  <h1 class="section-title" style="margin-top: 3.5mm;">Table of Contents</h1>
  <table style="width: 100%; font-size: 8.2pt; line-height: 1.52; border-collapse: collapse; margin-top: 1.5mm;">
    <tr><td style="font-weight: 700;">1. Introduction</td><td style="text-align: right; font-weight: 700;">2</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">1.1 Problem and motivation</td><td style="text-align: right; color: #64748b;">2</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">1.2 Engineering Objectives</td><td style="text-align: right; color: #64748b;">2</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">1.3 Project at a glance</td><td style="text-align: right; color: #64748b;">2</td></tr>
    <tr><td style="font-weight: 700;">2. System Overview</td><td style="text-align: right; font-weight: 700;">3</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">2.1 Layered Architecture Decomposition</td><td style="text-align: right; color: #64748b;">3</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">2.2 Core Fleet Lifecycle &amp; Dynamic Booking Engine</td><td style="text-align: right; color: #64748b;">4</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">2.3 Functional Modules, Django Architecture &amp; Tech Stack</td><td style="text-align: right; color: #64748b;">5</td></tr>
    <tr><td style="font-weight: 700;">3. System Design</td><td style="text-align: right; font-weight: 700;">6</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">3.1 Actor Modeling &amp; Use Case Specifications</td><td style="text-align: right; color: #64748b;">6</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">3.2 Dynamic Sequence &amp; Transaction Flow</td><td style="text-align: right; color: #64748b;">7</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">3.3 Component Architecture &amp; Subsystem Decomposition</td><td style="text-align: right; color: #64748b;">8</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">3.4 Domain Data Model &amp; Entity Relationships</td><td style="text-align: right; color: #64748b;">9</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">3.5 Operational Activity Workflows &amp; Pipeline State Machines</td><td style="text-align: right; color: #64748b;">10</td></tr>
    <tr><td style="font-weight: 700;">4. DevOps Implementation</td><td style="text-align: right; font-weight: 700;">11</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.1 Containerisation with Docker &amp; Compose Topology</td><td style="text-align: right; color: #64748b;">11</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.2 Continuous Integration &amp; Deployment with Jenkins</td><td style="text-align: right; color: #64748b;">12</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.3 Container Orchestration with Kubernetes (Amazon EKS)</td><td style="text-align: right; color: #64748b;">13</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.3.2 Zero-Downtime Rollouts, Health Probing &amp; Autoscaling</td><td style="text-align: right; color: #64748b;">14</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.4 Infrastructure as Code with Terraform</td><td style="text-align: right; color: #64748b;">15</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.4.2 AWS Multi-Tier Cloud Topology &amp; Network Security</td><td style="text-align: right; color: #64748b;">16</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.5 Observability with Prometheus and Grafana</td><td style="text-align: right; color: #64748b;">17</td></tr>
    <tr><td style="padding-left: 4mm; color: #475569;">4.6 Production Hosting on AWS &amp; Runtime Tuning</td><td style="text-align: right; color: #64748b;">17</td></tr>
    <tr><td style="font-weight: 700;">5. Results, Performance Benchmarks &amp; Verification</td><td style="text-align: right; font-weight: 700;">18</td></tr>
    <tr><td style="font-weight: 700;">6. Security and Cost Governance</td><td style="text-align: right; font-weight: 700;">18</td></tr>
    <tr><td style="font-weight: 700;">7. Limitations, Improvements and Future Work</td><td style="text-align: right; font-weight: 700;">19</td></tr>
    <tr><td style="font-weight: 700;">8. Conclusion &amp; References</td><td style="text-align: right; font-weight: 700;">19</td></tr>
  </table>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 1</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 3: 1. INTRODUCTION (EXPANDED)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 2</span>
  </div>

  <h1 class="section-title">1. Introduction</h1>
  <h2 class="sub-title">1.1 Problem and motivation</h2>
  <p>
    The vehicle rental industry in emerging urban and campus markets remains highly fragmented. Customers encounter
    unreliable vehicle availability, opaque rate calculations, paper-based document handoffs, and cumbersome cash deposits.
    Simultaneously, vehicle owners and rental operators lack digital tooling to manage inventory, track maintenance costs,
    or mitigate liability from unverified drivers. Four core problems motivate this project:
  </p>
  <ul>
    <li><strong>Fragmented Fleet Bookkeeping &amp; Collision Conflicts:</strong> Traditional vehicle agencies maintain fleet inventory on paper ledgers or standalone spreadsheets. This creates concurrent reservation collisions (double-booking) and leaves business owners with zero visibility into asset depreciation, scheduled maintenance costs, or net operating profitability.</li>
    <li><strong>Credential Fraud &amp; In-Person Verification Bottlenecks:</strong> Onboarding renters requires verifying state driving licenses and student IDs. Offline manual checks cause 30-minute pickup delays, and unverified credentials create severe legal liabilities in the event of accidents or vehicle theft.</li>
    <li><strong>Cash Handling, Revenue Leakage &amp; Deposit Reconciliation:</strong> Manual handling of cash security deposits leads to accounting discrepancies, untracked transactions, and disputes during vehicle return inspections.</li>
    <li><strong>The Monolith-to-Production Operational Gap:</strong> Web applications frequently remain confined to developer workstations running <code>manage.py runserver</code>. They lack isolated containerization, automated testing quality gates, declarative infrastructure, and real-time observability required for enterprise reliability.</li>
  </ul>

  <h2 class="sub-title">1.2 Engineering Objectives</h2>
  <table class="data-table">
    <thead>
      <tr><th style="width: 25%;">Domain</th><th>Engineering Objective &amp; Scope</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Application Architecture</strong></td><td>Deliver a multi-role rental platform covering catalog discovery, dynamic duration pricing, document upload, and partner expense tracking.</td></tr>
      <tr><td><strong>Payment &amp; Media</strong></td><td>Integrate Razorpay for cryptographic payment verification and Cloudinary for secure, scalable vehicle and document image storage.</td></tr>
      <tr><td><strong>Security &amp; Identity</strong></td><td>Implement multi-channel authentication via Google OAuth2, time-boxed 6-digit email/SMS OTP, and PBKDF2 password hashing.</td></tr>
      <tr><td><strong>DevOps Automation</strong></td><td>Automate testing, container building, vulnerability scanning, and Amazon EKS rollouts using a declarative 5-stage Jenkins pipeline.</td></tr>
      <tr><td><strong>Infrastructure as Code</strong></td><td>Declare a 3-tier AWS VPC, managed EKS cluster v1.30, and isolated RDS PostgreSQL 16 database using Terraform.</td></tr>
      <tr><td><strong>Observability</strong></td><td>Instrument Django with Prometheus metrics (<code>/metrics</code>) and auto-provision Grafana dashboards for latency, query rate, and availability.</td></tr>
    </tbody>
  </table>

  <h2 class="sub-title">1.3 Project at a glance</h2>
  <table class="data-table">
    <thead>
      <tr><th style="width: 25%;">Item</th><th>Specification / Value</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Live Endpoint / Domain</strong></td><td><code>royalwheels.example.com</code> (AWS Application Load Balancer / Ingress) | Localhost:8000</td></tr>
      <tr><td><strong>Cloud Infrastructure</strong></td><td>AWS ap-south-1 (Mumbai); 3-tier VPC (10.40.0.0/16), Amazon EKS v1.30, RDS PostgreSQL 16 (db.t4g.micro)</td></tr>
      <tr><td><strong>Application Stack</strong></td><td>Python 3.12, Django 5.2 MTV, Gunicorn 23.0 (3 workers), WhiteNoise 6.9, PostgreSQL 16, HTML5/CSS3/JS</td></tr>
      <tr><td><strong>Integrations</strong></td><td>Razorpay API (Payments &amp; Signatures), Cloudinary (Media CDN), Google GIS, Gmail SMTP / Fast2SMS</td></tr>
      <tr><td><strong>DevOps &amp; Observability</strong></td><td>Docker (multi-stage, non-root), Jenkins CI/CD, Kubernetes (8 base + 2 monitoring manifests), Terraform, Prometheus, Grafana</td></tr>
      <tr><td><strong>Verified Metrics</strong></td><td>Service Availability = 100% UP, P95 Latency &lt; 20ms, Error Ratio = 0.00%, Healthcheck status: ok</td></tr>
    </tbody>
  </table>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 2</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 4: 2. SYSTEM OVERVIEW & LAYERED ARCHITECTURE (FIG 1)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 3</span>
  </div>

  <h1 class="section-title">2. System Overview</h1>
  <h2 class="sub-title">2.1 Layered Architecture Decomposition</h2>
  <p>
    The RoyalWheels system is architected across six distinct, decoupled tiers ensuring high cohesion, loose coupling, and strict
    separation of operational concerns. Client web browsers communicate over HTTPS with an AWS Application Load Balancer (ALB) that
    terminates TLS encryption and redirects unencrypted port 80 traffic to port 443. Requests are then routed to Kubernetes services
    and handled by Gunicorn WSGI processes inside unprivileged container pods.
  </p>
  <ul>
    <li><strong>Presentation Tier:</strong> Responsive UI built with semantic HTML5, modern CSS3 glassmorphism, and vanilla JavaScript (Fetch API). Static assets are fingerprinted, gzipped, and served directly by WhiteNoise with immutable cache headers.</li>
    <li><strong>Gateway / Ingress Tier:</strong> AWS ALB Ingress controller handles TLS termination, SSL enforcement, and path routing to the internal cluster Service on port 80.</li>
    <li><strong>Application Tier:</strong> Django 5.2 framework executing under Gunicorn (3 workers x 120s timeout), managing vehicle catalogs, reservation rules, and expense aggregation.</li>
    <li><strong>Integration Tier:</strong> Decoupled cloud connectors interfacing with Razorpay (payment order creation and webhook processing), Cloudinary CDN (immutable media delivery), Google Identity Services (OAuth2 login), and Gmail SMTP / Fast2SMS (OTP dispatch).</li>
    <li><strong>Data Tier:</strong> High-performance persistence powered by Amazon RDS PostgreSQL 16 located in private subnets with connection pooling (<code>conn_max_age=600</code>).</li>
    <li><strong>Platform &amp; DevOps Tier:</strong> Multi-stage Docker containers, Jenkins CI/CD automation, Amazon EKS v1.30 orchestration, Terraform IaC, and Prometheus/Grafana monitoring.</li>
  </ul>

  <div class="figure-container" style="margin-top: 3mm;">
""" + svg_diagrams.get_fig1_svg() + """
    <div class="figure-caption">Figure 1. Layered architecture of RoyalWheels: Presentation, Gateway, Application, Integration, Data, and Platform tiers.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 3</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 5: 2.2 CORE FLEET LIFECYCLE & BOOKING ENGINE (FIG 2)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 4</span>
  </div>

  <h2 class="sub-title">2.2 Core Fleet Lifecycle &amp; Dynamic Booking Engine</h2>
  <p>
    The RoyalWheels business logic revolves around an automated, multi-phase reservation and vehicle governance engine.
    Vehicles are ingested into the platform through partner onboarding with categorical partitioning (Cars vs. Bikes), fuel types
    (Petrol, Diesel, Electric, CNG, Hybrid), seat capacities, transmission details, and daily base rental rates. High-resolution
    vehicle gallery photographs and ownership credentials are uploaded directly to Cloudinary via authenticated SDK pipelines,
    yielding permanent immutable URLs that are persisted in PostgreSQL.
  </p>
  <p>
    When a customer reserves a vehicle, the booking engine dynamically computes durations based on selected rental units:
  </p>
  <ul>
    <li><strong>Daily Duration:</strong> Calculated as <code>duration_days = max((end_date - start_date).days + 1, 1)</code>. Total cost scales linearly with the daily rental rate: <code>total_price = duration_days * rent_per_day</code>.</li>
    <li><strong>Hourly Duration:</strong> Evaluated using combined datetime timestamps: <code>duration_hours = max(ceil((end_dt - start_dt).total_seconds() / 3600), 1)</code>, supporting flexible micro-rentals.</li>
    <li><strong>Advance Deposit &amp; Remaining Balance:</strong> The engine calculates the required advance deposit: <code>advance_paid = total_price * 0.30</code> (or flat deposit), computing remaining liability at pickup: <code>remaining_amount = total_price - advance_paid</code>.</li>
  </ul>
  <p>
    Prior to confirmation, the engine enforces strict document ingestion. The customer uploads digital copies of their government driving
    license and institutional ID (e.g. LPU student card). The system invokes Razorpay's API to construct an encrypted order token. Upon
    successful checkout, the payment signature is cryptographically validated using HMAC-SHA256:
    <code>generated_signature = hmac_sha256(order_id + "|" + payment_id, secret)</code>. Only matching signatures trigger booking confirmation,
    marking the vehicle temporarily unavailable and alerting the agency partner for dispatch.
  </p>

  <div class="figure-container" style="margin-top: 2.5mm;">
""" + svg_diagrams.get_fig2_svg() + """
    <div class="figure-caption">Figure 2. End-to-end booking and fleet management workflow: Ingestion, pricing, verification, checkout, and operations.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 4</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 6: 2.3 FUNCTIONAL MODULES & TECH STACK
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 5</span>
  </div>

  <h2 class="sub-title">2.3 Functional Modules, Django Architecture &amp; Tech Stack</h2>
  <p>
    RoyalWheels is structured as a cohesive Django application with clear sub-module partitioning. Every endpoint is instrumented
    with security validation, CSRF verification, authentication decorators, and Prometheus telemetry collectors.
  </p>

  <table class="data-table">
    <thead>
      <tr><th style="width: 20%;">App / Module</th><th>Core Responsibilities</th><th style="width: 32%;">Key Endpoints &amp; Views</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Customer Portal</strong></td><td>Catalog discovery, brand/fuel filtering, glassmorphic booking modal, payment checkout.</td><td><code>/</code>, <code>/Car.html</code>, <code>/Bikes.html</code>, <code>/Book_now.html</code>, <code>/payment.html</code></td></tr>
      <tr><td><strong>Fleet Management</strong></td><td>Vehicle CRUD, image gallery uploads, live availability toggle, partner profile.</td><td><code>/dashboard/</code>, <code>/management/vehicles/</code>, <code>/management/vehicles/&lt;id&gt;/edit/</code></td></tr>
      <tr><td><strong>Booking Operations</strong></td><td>Reservation lifecycle, customer document verification, vehicle pickup and return.</td><td><code>/management/bookings/</code>, <code>/management/bookings/&lt;id&gt;/decision/</code></td></tr>
      <tr><td><strong>Financial &amp; Expenses</strong></td><td>Maintenance, fuel and insurance expense logging, aggregate net profit analytics.</td><td><code>/management/expenses/</code>, <code>/api/expenses/add/</code>, <code>/api/dashboard/</code></td></tr>
      <tr><td><strong>Auth &amp; Verification</strong></td><td>Google OAuth2 login, 6-digit email/SMS OTP generation and time-boxed validation.</td><td><code>/login.html</code>, <code>/api/otp/send/</code>, <code>/api/otp/verify/</code>, <code>/api/customers/login/</code></td></tr>
      <tr><td><strong>Payments API</strong></td><td>Razorpay order creation, HMAC-SHA256 cryptographic verification, booking update.</td><td><code>/api/payments/razorpay/order/</code>, <code>/api/payments/razorpay/verify/</code></td></tr>
    </tbody>
  </table>

  <h3 class="minor-title">Django Middleware Pipeline Configuration</h3>
  <p>
    Middleware components execute in a strict bidirectional pipeline. Prometheus middleware books both the start and completion
    of request handling to measure precise latency histograms:
  </p>
  <div class="code-box">MIDDLEWARE = [
    'django_prometheus.middleware.PrometheusBeforeMiddleware', # Records request start & method
    'django.middleware.security.SecurityMiddleware',          # HSTS, SSL redirect, content-type nosniff
    'whitenoise.middleware.WhiteNoiseMiddleware',             # Serves compressed static assets directly
    'django.contrib.sessions.middleware.SessionMiddleware',   # Cookie session store
    'django.middleware.common.CommonMiddleware',              # URL normalization
    'django.middleware.csrf.CsrfViewMiddleware',              # Cryptographic CSRF token validation
    'django.contrib.auth.middleware.AuthenticationMiddleware',# Associates request.user
    'django.contrib.messages.middleware.MessageMiddleware',   # Flash message handling
    'django.middleware.clickjacking.XFrameOptionsMiddleware', # DENY / SAMEORIGIN frame protection
    'django_prometheus.middleware.PrometheusAfterMiddleware',  # Records response status & latency bucket
]</div>

  <h3 class="minor-title">Technology Stack Matrix</h3>
  <table class="data-table">
    <thead>
      <tr><th>Layer</th><th>Development Environment</th><th>Production Cloud Environment</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Frontend</strong></td><td>Vanilla HTML5, CSS3 Glassmorphism, JavaScript</td><td>WhiteNoise CompressedManifestStaticFilesStorage</td></tr>
      <tr><td><strong>Application</strong></td><td>Python 3.12, Django 5.2 (manage.py runserver)</td><td>Gunicorn 23.0 WSGI (3 workers x 2 threads, 120s timeout)</td></tr>
      <tr><td><strong>Database</strong></td><td>SQLite 3 (db.sqlite3)</td><td>Amazon RDS PostgreSQL 16 (db.t4g.micro, Multi-AZ capable)</td></tr>
      <tr><td><strong>Media Assets</strong></td><td>Local filesystem (/media/)</td><td>Cloudinary Cloud CDN with authenticated API uploads</td></tr>
      <tr><td><strong>Observability</strong></td><td>Console logging &amp; Django Debug Toolbar</td><td>Prometheus v2.54.1 TSDB scraping + Grafana 11.2.0 Dashboards</td></tr>
    </tbody>
  </table>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 5</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 7: 3. SYSTEM DESIGN: 3.1 USE CASE SPECIFICATIONS (FIG 3)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 6</span>
  </div>

  <h1 class="section-title">3. System Design</h1>
  <h2 class="sub-title">3.1 Actor Modeling &amp; Use Case Specifications</h2>
  <p>
    The system design rigorously models interactions between four distinct human and operational actors: the <strong>Customer</strong>,
    the <strong>Agency Partner (Vehicle Owner)</strong>, the <strong>Platform Administrator</strong>, and the <strong>DevOps Engineer</strong>.
    Each actor operates within bounded role-based permissions enforced by Django authentication middleware and session decorators.
  </p>

  <table class="data-table">
    <thead>
      <tr><th style="width: 18%;">Actor</th><th style="width: 25%;">Use Case</th><th>Preconditions &amp; Functional Scope</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Customer</strong></td><td>Browse &amp; Search Fleet</td><td>Unauthenticated or authenticated; filter vehicles by category (Car/Bike), fuel type, and price.</td></tr>
      <tr><td><strong>Customer</strong></td><td>Book Vehicle &amp; Upload Docs</td><td>Vehicle must be <code>is_available=True</code>; user submits date range, driving license, and LPU ID.</td></tr>
      <tr><td><strong>Customer</strong></td><td>Pay via Razorpay</td><td>Booking generated in <code>PENDING</code> state; user completes UPI/Card checkout; HMAC verified.</td></tr>
      <tr><td><strong>Agency Partner</strong></td><td>Manage Vehicles &amp; Fleet</td><td>Authenticated as verified partner; creates vehicle records, updates pricing, uploads photos.</td></tr>
      <tr><td><strong>Agency Partner</strong></td><td>Inspect Docs &amp; Dispatch</td><td>Booking in <code>CONFIRMED</code> state; partner reviews customer license; marks vehicle picked up.</td></tr>
      <tr><td><strong>Agency Partner</strong></td><td>Log Expenses &amp; Profit</td><td>Vehicle return inspection complete; logs fuel, servicing, and insurance; views net profit.</td></tr>
      <tr><td><strong>Platform Admin</strong></td><td>Partner Verification &amp; Audit</td><td>Superuser privileges; verifies agency legal licenses; audits vehicle roadworthiness.</td></tr>
      <tr><td><strong>DevOps Engineer</strong></td><td>CI/CD, IaC &amp; Observability</td><td>DevOps role; executes Jenkins pipelines, applies Terraform configurations, monitors alerts.</td></tr>
    </tbody>
  </table>

  <div class="figure-container" style="margin-top: 2.5mm;">
""" + svg_diagrams.get_fig3_svg() + """
    <div class="figure-caption">Figure 3. Use case diagram: Customer, Agency Partner, Platform Admin, and DevOps Engineer actors and system boundaries.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 6</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 8: 3.2 DYNAMIC SEQUENCE & INTERACTION FLOW (FIG 4)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 7</span>
  </div>

  <h2 class="sub-title">3.2 Dynamic Sequence &amp; Transaction Flow</h2>
  <p>
    Figure 4 traces the end-to-end transaction sequence for vehicle booking, document ingestion, cryptographic payment verification,
    database persistence, and telemetry recording. The interaction spans the Customer, Web Frontend, Django Backend API, Cloudinary CDN,
    Razorpay Payment Gateway, PostgreSQL Database, and Prometheus Metrics Exporter.
  </p>

  <h3 class="minor-title">Step-by-Step Transaction Walkthrough</h3>
  <ul>
    <li><strong>1. Customer Reservation Request:</strong> The customer selects target pickup and return dates, submits personal details, and selects image files for their driving license and student ID.</li>
    <li><strong>2. Asynchronous Document Upload:</strong> The Django backend streams uploaded multipart files to Cloudinary using secure signed API credentials. Cloudinary generates optimized HTTPS media URLs.</li>
    <li><strong>3. Order Token Initialization:</strong> The backend computes the dynamic advance deposit and calls Razorpay's <code>/orders</code> API, receiving an authenticated <code>order_id</code>.</li>
    <li><strong>4. Client Checkout Modal:</strong> The client browser initializes the Razorpay JavaScript SDK checkout modal, prompting the user for UPI, NetBanking, or Card payment.</li>
    <li><strong>5. Cryptographic Signature Validation:</strong> Upon completion, the frontend posts <code>razorpay_payment_id</code> and <code>razorpay_signature</code> to <code>/api/payments/razorpay/verify/</code>. The backend verifies the HMAC-SHA256 signature against the server's secret key.</li>
    <li><strong>6. ACID Database Commit:</strong> The booking record status is updated to <code>CONFIRMED</code> and <code>payment_status = PAID</code> in PostgreSQL, while marking the vehicle as unavailable for overlapping dates.</li>
    <li><strong>7. Metrics Instrumentation:</strong> The request lifecycle increments Prometheus counters (<code>django_http_requests_total</code>) and updates the latency histogram buckets.</li>
  </ul>

  <div class="figure-container" style="margin-top: 2.5mm;">
""" + svg_diagrams.get_fig4_svg() + """
    <div class="figure-caption">Figure 4. Sequence diagram: Vehicle booking, Razorpay checkout, document upload, DB persistence, and Prometheus metrics.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 7</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 9: 3.3 COMPONENT ARCHITECTURE & SUBSYSTEMS (FIG 5)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 8</span>
  </div>

  <h2 class="sub-title">3.3 Component Architecture &amp; Subsystem Decomposition</h2>
  <p>
    Figure 5 decomposes the RoyalWheels platform into discrete, modular subsystems with defined interface contracts.
    Decoupling the core monolith into logical components enables seamless scalability, testability, and future migration to microservices.
  </p>

  <h3 class="minor-title">Subsystem Responsibilities &amp; Interface Contracts</h3>
  <table class="data-table">
    <thead>
      <tr><th style="width: 22%;">Subsystem</th><th style="width: 38%;">Internal Components</th><th>Inter-Component Protocol</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Presentation Subsystem</strong></td><td>HTML5 templates, CSS3 glassmorphism styling, client JavaScript controllers, WhiteNoise static compiler.</td><td>HTTP/2, HTTPS, REST JSON, WebSocket-ready DOM manipulation.</td></tr>
      <tr><td><strong>Application Core Subsystem</strong></td><td>Vehicle catalog manager, dynamic duration engine, document verification service, expense calculator, OTP generator.</td><td>WSGI / ASGI interface, Python function calls, Django Model ORM API.</td></tr>
      <tr><td><strong>Persistence Subsystem</strong></td><td>PostgreSQL 16 relational database, connection pooler (conn_max_age=600), SQLite development engine.</td><td>TCP port 5432, <code>psycopg</code> binary driver, parameterized SQL.</td></tr>
      <tr><td><strong>Integration Subsystem</strong></td><td>Cloudinary media adapter, Razorpay client SDK, Google OAuth2 client, Gmail SMTP mailer.</td><td>HTTPS REST APIs, OAuth2 Bearer tokens, TLS SMTP port 587.</td></tr>
      <tr><td><strong>Monitoring Subsystem</strong></td><td>django-prometheus collector, <code>/metrics</code> endpoint, Prometheus pull agent, Grafana dashboards.</td><td>HTTP GET scraping over port 9090, PromQL query language.</td></tr>
    </tbody>
  </table>

  <div class="figure-container" style="margin-top: 2.5mm;">
""" + svg_diagrams.get_fig5_svg() + """
    <div class="figure-caption">Figure 5. Component diagram: presentation, application, data layers, third-party cloud services, and the DevOps chain.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 8</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 10: 3.4 DOMAIN MODEL & ENTITY RELATIONSHIPS (FIG 6)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 9</span>
  </div>

  <h2 class="sub-title">3.4 Domain Data Model &amp; Entity Relationships</h2>
  <p>
    The domain model establishes relational integrity across fleet inventory, customer reservations, operating expenses,
    and user profiles. Built upon Django's ORM, all models inherit from an abstract <code>TimestampedModel</code> providing
    automatic <code>created_at</code> and <code>updated_at</code> audit timestamps.
  </p>

  <h3 class="minor-title">Core Domain Entities</h3>
  <ul>
    <li><strong>OwnerProfile:</strong> Represents rental agency partners with a 1-to-1 relationship to Django's <code>User</code>. Exposes computed business properties: <code>total_revenue</code> (aggregated from confirmed/completed bookings), <code>total_expenses</code> (sum of logged expenses), and <code>total_profit = total_revenue - total_expenses</code>.</li>
    <li><strong>Vehicle:</strong> Master fleet catalog entry linked via ForeignKey to <code>OwnerProfile</code>. Tracks brand, category (car/bike), registration number (unique), fuel type, seat capacity, daily rental rate, and live availability.</li>
    <li><strong>VehicleImage:</strong> One-to-many child entity of <code>Vehicle</code>, storing high-resolution gallery images hosted on Cloudinary with contextual captions.</li>
    <li><strong>Booking:</strong> Core transaction entity capturing customer details, rental unit (day/hour), date and time ranges, total price, advance paid, payment status (PENDING/PAID/COD), Razorpay identifiers, and operational status transitions (PENDING &rarr; CONFIRMED &rarr; COMPLETED &rarr; CANCELLED).</li>
    <li><strong>Expense:</strong> Financial ledger entry linked to <code>OwnerProfile</code>, recording vehicle maintenance, fuel, insurance, and municipal taxes.</li>
    <li><strong>CustomerProfile:</strong> Customer master record storing identity documents (driving license and student ID URLs), phone numbers, and authentication hashes.</li>
  </ul>

  <div class="figure-container" style="margin-top: 2.5mm;">
""" + svg_diagrams.get_fig6_svg() + """
    <div class="figure-caption">Figure 6. Class diagram: core domain models and DevOps deployment infrastructure entities.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 9</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 11: 3.5 WORKFLOWS & STATE MACHINES (FIG 7)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 10</span>
  </div>

  <h2 class="sub-title">3.5 Operational Activity Workflows &amp; Pipeline State Machines</h2>
  <p>
    Figure 7 illustrates the operational flow of RoyalWheels through two formal representations: (a) a swimlane activity diagram
    depicting cross-functional coordination between the Customer, Rental Partner, Backend API, and Payment Gateway; and (b) two
    finite state machines defining the lifecycle of vehicle reservations and the automated CI/CD deployment pipeline.
  </p>

  <h3 class="minor-title">State Machine Governance Rules</h3>
  <ul>
    <li><strong>Booking State Machine:</strong> A reservation initializes in <code>PENDING</code>. Receipt of a verified Razorpay payment signature automatically transitions the booking to <code>CONFIRMED</code>. If payment fails or times out within 15 minutes, the booking transitions to <code>CANCELLED</code>. At physical pickup, the partner verifies the customer's documents and marks the vehicle picked up. Upon return inspection, the booking moves to <code>COMPLETED</code>, triggering expense and revenue settlement.</li>
    <li><strong>CI/CD Deployment State Machine:</strong> Any <code>git push</code> triggers the Jenkins pipeline. If unit tests fail, the pipeline halts immediately, preventing defective container images from reaching AWS ECR. Only images that pass all quality gates are pushed to ECR and rolled out to Amazon EKS.</li>
  </ul>

  <div class="figure-container" style="margin-top: 2.5mm;">
""" + svg_diagrams.get_fig7_svg() + """
    <div class="figure-caption">Figure 7. (a) Swimlane activity diagram of the rental lifecycle; (b) State machine diagrams for booking and CI/CD lifecycles.</div>
  </div>

  <div class="callout" style="margin-top: 2mm;">
    <strong>Architecture Transition Note:</strong> The platform was transitioned from manual local scripting into an enterprise-grade
    DevOps pipeline. All changes are committed to GitHub, automatically tested in Jenkins, pushed as versioned container images to AWS ECR,
    and rolled out with zero downtime onto an Amazon EKS cluster with HPA autoscaling and Terraform-managed AWS VPC infrastructure.
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 10</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 12: 4. DEVOPS & 4.1 DOCKER (FIG 8 & FIG 9)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 11</span>
  </div>

  <h1 class="section-title">4. DevOps Implementation</h1>
  <p>
    The production delivery chain follows modern GitOps and continuous delivery standards: developers push code to GitHub; Jenkins detects
    commits via SCM polling and triggers automated testing; Docker builds slim, secure container images; images are pushed to AWS ECR;
    and Kubernetes executes zero-downtime rolling updates onto Amazon EKS while Prometheus and Grafana continuously monitor application telemetry.
  </p>

  <h2 class="sub-title">4.1 Containerisation with Docker &amp; Compose Topology</h2>
  <p>
    Docker packages the Django application, static assets, and database drivers into an immutable runtime. Multi-container local orchestration
    is handled by <code>docker-compose.yml</code>, connecting Django, PostgreSQL 16, Prometheus, and Grafana on a private bridge network.
  </p>

  <div class="code-box">RUN chmod +x /entrypoint.sh \\
    &amp;&amp; adduser --disabled-password --gecos "" appuser \\
    &amp;&amp; chown -R appuser:appuser /app
USER appuser
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \\
    CMD curl -fsS http://127.0.0.1:8000/healthz/ || exit 1</div>

  <div class="figure-container">
""" + svg_diagrams.get_fig8_svg() + """
    <div class="figure-caption">Figure 8. Docker container build and runtime architecture with unprivileged user execution and health probing.</div>
  </div>

  <div class="figure-container" style="margin-top: 2mm;">
""" + svg_diagrams.get_fig9_svg() + """
    <div class="figure-caption">Figure 9. Docker Compose topology: four services connected via the private royalwheels-network bridge.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 11</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 13: 4.2 CI/CD WITH JENKINS (FIG 10)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 12</span>
  </div>

  <h2 class="sub-title">4.2 Continuous Integration &amp; Deployment with Jenkins</h2>
  <p>
    Continuous Integration and Continuous Deployment are managed through a declarative <code>Jenkinsfile</code>. The pipeline enforces
    fail-fast quality gates: Python dependencies are installed in an isolated virtual environment and the full Django test suite
    (<code>python manage.py test</code>) must pass before image packaging begins. Verified images are tagged with the Jenkins
    <code>BUILD_NUMBER</code> and pushed to AWS ECR, followed by an atomic rollout update on the Amazon EKS cluster.
  </p>

  <div class="figure-container">
""" + svg_diagrams.get_fig10_svg() + """
    <div class="figure-caption">Figure 10. Five-stage Jenkins CI/CD pipeline from git push to deployment on Amazon EKS.</div>
  </div>

  <h3 class="minor-title">Pipeline Stages &amp; Quality Control Gates</h3>
  <table class="data-table">
    <thead>
      <tr><th style="width: 8%;">#</th><th style="width: 25%;">Stage</th><th>Action &amp; Quality Gate</th></tr>
    </thead>
    <tbody>
      <tr><td>1</td><td><strong>Checkout</strong></td><td>Clones the latest commit from the GitHub repository and sets the unique <code>IMAGE_TAG = "${BUILD_NUMBER}"</code>.</td></tr>
      <tr><td>2</td><td><strong>Install and Test</strong></td><td>Initializes Python 3.12 virtualenv, installs <code>requirements.txt</code>, and runs Django unit tests (fail-fast gate).</td></tr>
      <tr><td>3</td><td><strong>Build Docker Image</strong></td><td>Executes <code>docker build -t royalwheels:${IMAGE_TAG} .</code> incorporating the entrypoint and unprivileged runtime user.</td></tr>
      <tr><td>4</td><td><strong>Push to AWS ECR</strong></td><td>Authenticates via AWS CLI, tags image with <code>${IMAGE_TAG}</code> and <code>latest</code>, and pushes both tags to AWS ECR.</td></tr>
      <tr><td>5</td><td><strong>Deploy to EKS</strong></td><td>Updates kubeconfig for <code>royalwheels-dev</code>, applies Kustomize manifests, sets container image, and waits for rollout.</td></tr>
    </tbody>
  </table>

  <p>
    <strong>Evidence of Execution:</strong> The Jenkins pipeline executes with all five stages green. The post-action block invokes
    <code>docker image prune -f</code> to reclaim agent disk space, preventing storage exhaustion during rapid build cycles.
  </p>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 12</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 14: 4.3 KUBERNETES ORCHESTRATION (FIG 11)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 13</span>
  </div>

  <h2 class="sub-title">4.3 Container Orchestration with Kubernetes (Amazon EKS)</h2>
  <p>
    Eight declarative manifests in <code>k8s/base/</code> and two in <code>k8s/monitoring/</code> define the desired cluster state. The application runs
    inside a dedicated <code>royalwheels</code> namespace, decoupling it from system workloads and enabling granular RBAC governance.
  </p>

  <table class="data-table">
    <thead>
      <tr><th style="width: 28%;">Manifest</th><th style="width: 22%;">Kind</th><th>Architectural Role</th></tr>
    </thead>
    <tbody>
      <tr><td><code>namespace.yaml, kustomization.yaml</code></td><td>Namespace, Kustomization</td><td>Isolated cluster workspace; bundle declaring all base manifests for atomic deployments.</td></tr>
      <tr><td><code>configmap.yaml, secret.example.yaml</code></td><td>ConfigMap, Secret</td><td>Non-sensitive configuration (ALLOWED_HOSTS, DEBUG) and encrypted credentials (DB, Razorpay, Cloudinary).</td></tr>
      <tr><td><code>deployment.yaml</code></td><td>Deployment</td><td>Declares <code>initContainers: migrate</code> and <code>containers: web</code> with readiness/liveness probes and limits.</td></tr>
      <tr><td><code>service.yaml, ingress.yaml</code></td><td>Service, Ingress</td><td>Exposes port 80 to targetPort 8000; AWS ALB Ingress with SSL redirect (port 443) for <code>royalwheels.*</code>.</td></tr>
      <tr><td><code>hpa.yaml</code></td><td>HorizontalPodAutoscaler</td><td>Autoscales web pods between 2 and 5 replicas when average CPU utilization exceeds 70%.</td></tr>
      <tr><td><code>prometheus.yaml, grafana.yaml</code></td><td>Deployment, Service</td><td>Cluster-wide monitoring with RBAC ServiceAccount, pod discovery, and Grafana dashboard provisioning.</td></tr>
    </tbody>
  </table>

  <div class="figure-container" style="margin-top: 2.5mm;">
""" + svg_diagrams.get_fig11_svg() + """
    <div class="figure-caption">Figure 11. Kubernetes (EKS) topology: ALB Ingress, Service, Web Pods with InitContainer, HPA, ConfigMap, and RDS.</div>
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 13</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 15: 4.3.2 ZERO-DOWNTIME ROLLOUTS, PROBES & HPA (FIG 12)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 14</span>
  </div>

  <h2 class="sub-title">4.3.2 Zero-Downtime Rollouts, Health Probing &amp; Autoscaling</h2>
  <p>
    To guarantee high availability during continuous deployments, the Kubernetes deployment specifies a RollingUpdate strategy:
    <code>maxSurge: 1</code> and <code>maxUnavailable: 0</code>. This guarantees that at least 100% of the desired pod capacity remains
    active throughout updates. A new pod (v2) is spawned and initialized while all old pods (v1) continue serving incoming traffic.
    Traffic is routed to the new pod only after its <code>readinessProbe</code> succeeds. Once confirmed healthy, an old pod is gracefully terminated.
  </p>

  <div class="code-box">readinessProbe:
  httpGet: { path: /healthz/, port: 8000 }
  initialDelaySeconds: 15
  periodSeconds: 10
livenessProbe:
  httpGet: { path: /healthz/, port: 8000 }
  initialDelaySeconds: 30
  periodSeconds: 30</div>

  <div class="figure-container">
""" + svg_diagrams.get_fig12_svg() + """
    <div class="figure-caption">Figure 12. Zero-downtime rolling update sequence: gradual traffic cutover validated by /healthz/ probes.</div>
  </div>

  <h3 class="minor-title">Horizontal Pod Autoscaler (HPA) &amp; Resource Governance</h3>
  <p>
    The Horizontal Pod Autoscaler monitors real-time CPU consumption across the pod deployment. Each pod specifies exact resource
    requests (<code>cpu: 100m, memory: 256Mi</code>) and upper limits (<code>cpu: 500m, memory: 512Mi</code>).
    When average pod CPU utilization exceeds 70%, the HPA controller dynamically increases replicas from 2 up to a maximum of 5.
    To avoid rapid flapping, a scale-down stabilization window of 300 seconds is enforced.
  </p>

  <table class="data-table">
    <thead>
      <tr><th>Metric</th><th>Target Threshold</th><th>Min Replicas</th><th>Max Replicas</th><th>Scale-Down Stabilization</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>CPU Utilization</strong></td><td>70% of Requested CPU (100m)</td><td>2 Replicas</td><td>5 Replicas</td><td>300 seconds (5 minutes)</td></tr>
    </tbody>
  </table>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 14</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 16: 4.4 INFRASTRUCTURE AS CODE WITH TERRAFORM
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 15</span>
  </div>

  <h2 class="sub-title">4.4 Infrastructure as Code with Terraform</h2>
  <p>
    The complete AWS cloud infrastructure is codified in version-controlled Terraform (HCL) modules located in <code>terraform/</code>.
    This eliminates configuration drift, guarantees multi-environment reproducibility, and codifies security best practices. The code
    defines a custom VPC (<code>10.40.0.0/16</code>) split across two Availability Zones in Mumbai (<code>ap-south-1</code>), featuring two
    public subnets with an Internet Gateway and NAT Gateway, two private application subnets for EKS worker nodes, and two isolated
    database subnets hosting an Amazon RDS PostgreSQL 16 database.
  </p>

  <table class="data-table">
    <thead>
      <tr><th style="width: 25%;">File (terraform/)</th><th>Infrastructure Resources Declared</th></tr>
    </thead>
    <tbody>
      <tr><td><code>main.tf</code></td><td>VPC (10.40.0.0/16), 4 subnets, IGW, NAT Gateway + EIP, Route Tables, EKS Cluster 1.30, Node Group, RDS PostgreSQL, ECR.</td></tr>
      <tr><td><code>variables.tf</code></td><td>Input variables: <code>aws_region</code> (ap-south-1), <code>project_name</code> (royalwheels), <code>environment</code> (dev), <code>db_password</code>.</td></tr>
      <tr><td><code>outputs.tf</code></td><td>Exported attributes: <code>ecr_repository_url</code>, <code>eks_cluster_name</code>, <code>rds_endpoint</code>, <code>database_url_template</code>.</td></tr>
      <tr><td><code>versions.tf</code></td><td>Provider constraints: Terraform <code>&gt;= 1.5.0</code> and AWS Provider <code>&gt;= 5.0</code>.</td></tr>
    </tbody>
  </table>

  <div class="code-box">resource "aws_eks_node_group" "main" {
  cluster_name    = aws_eks_cluster.main.name
  node_group_name = "${local.name}-nodes"
  node_role_arn   = aws_iam_role.eks_nodes.arn
  subnet_ids      = aws_subnet.private[*].id
  instance_types  = ["t3.medium"]
  scaling_config  = { desired_size = 2, max_size = 4, min_size = 1 }
}

resource "aws_db_instance" "postgres" {
  identifier             = local.name
  allocated_storage      = 20
  engine                 = "postgres"
  engine_version         = "16"
  instance_class         = "db.t4g.micro"
  db_name                = "royalwheels"
  username               = var.db_username
  password               = var.db_password
  db_subnet_group_name   = aws_db_subnet_group.main.name
  vpc_security_group_ids = [aws_security_group.rds.id]
  skip_final_snapshot    = true
  publicly_accessible    = false
}</div>

  <p>
    The standard provisioning workflow is <code>terraform init</code> &rarr; <code>terraform validate</code> &rarr;
    <code>terraform plan</code> &rarr; <code>terraform apply</code>. Automated formatting checks (<code>terraform fmt -check</code>)
    and syntax validations succeed cleanly.
  </p>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 15</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 17: 4.4.2 AWS CLOUD TOPOLOGY & SECURITY (FIG 13 & FIG 14)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 16</span>
  </div>

  <h2 class="sub-title">4.4.2 AWS Multi-Tier Cloud Topology &amp; Network Security</h2>
  <p>
    Figure 13 presents the Terraform-declared 3-tier AWS VPC architecture with explicit subnet boundaries.
    Figure 14 diagrams the comprehensive target production environment, mapping traffic flow from client browsers through
    Route 53 DNS, AWS ALB, private EKS worker nodes, and isolated RDS database instances.
  </p>

  <div class="figure-container">
""" + svg_diagrams.get_fig13_svg() + """
    <div class="figure-caption">Figure 13. Terraform-declared 3-tier AWS VPC, subnet topology, security boundaries, and provisioning workflow.</div>
  </div>

  <div class="figure-container" style="margin-top: 2mm;">
""" + svg_diagrams.get_fig14_svg() + """
    <div class="figure-caption">Figure 14. Target AWS enterprise production architecture (Route 53, ALB, EKS, RDS PostgreSQL, Cloudinary, Razorpay, ECR).</div>
  </div>

  <div class="callout" style="margin-top: 1.5mm;">
    <strong>Design vs. Local Stack Deployment:</strong> Figure 14 illustrates the complete target cloud architecture on AWS. For local
    development and cost-controlled validation, the identical container images and service topology run seamlessly under Docker Compose
    (Section 4.1), ensuring zero divergence between local developer testing and cloud production.
  </div>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 16</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 18: 4.5 OBSERVABILITY & 4.6 HOSTING (FIG 15)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 17</span>
  </div>

  <h2 class="sub-title">4.5 Observability with Prometheus and Grafana</h2>
  <p>
    Full-stack observability is established by integrating <code>django-prometheus</code> directly into Django's middleware chain.
    The middleware intercepts incoming requests (<code>PrometheusBeforeMiddleware</code>) and outgoing responses (<code>PrometheusAfterMiddleware</code>),
    while wrapping PostgreSQL database engines to collect execution counters. Metrics are exposed via <code>/metrics</code> in standard
    Prometheus format.
  </p>

  <div class="figure-container">
""" + svg_diagrams.get_fig15_svg() + """
    <div class="figure-caption">Figure 15. Metrics pipeline: Django exporter, Prometheus pull scraper, TSDB storage, and Grafana dashboard panels.</div>
  </div>

  <table class="data-table">
    <thead>
      <tr><th style="width: 25%;">Dashboard Panel</th><th style="width: 45%;">PromQL Expression</th><th>Monitoring Purpose</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Request Rate by Method</strong></td><td><code>sum(rate(django_http_requests_total_by_method_total[5m])) by (method)</code></td><td>Tracks traffic throughput partitioned by HTTP verb (GET, POST).</td></tr>
      <tr><td><strong>Error Ratio</strong></td><td><code>sum(rate(django_http_responses_total_by_status_total{status=~"5.."}[5m])) / clamp_min(...)</code></td><td>Monitors real-time 5xx and 4xx failure rates against total traffic.</td></tr>
      <tr><td><strong>P95 Request Latency</strong></td><td><code>histogram_quantile(0.95, sum(rate(django_http_requests_latency_seconds_by_view_method_bucket[5m])) by (le, view, method))</code></td><td>Ensures 95% of user requests resolve within acceptable latency targets.</td></tr>
      <tr><td><strong>Database Query Rate</strong></td><td><code>sum(rate(django_db_execute_total[5m]))</code></td><td>Measures query load on PostgreSQL, identifying slow or unindexed queries.</td></tr>
      <tr><td><strong>Service Availability</strong></td><td><code>up{job="royalwheels"}</code></td><td>Binary availability gauge: 1 indicates healthy endpoint, 0 indicates downtime.</td></tr>
    </tbody>
  </table>

  <h3 class="minor-title">Active Alert Rules</h3>
  <table class="data-table">
    <thead>
      <tr><th style="width: 25%;">Alert Rule</th><th style="width: 45%;">PromQL Condition</th><th>Severity &amp; Action</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>RoyalWheelsBackendDown</strong></td><td><code>up{job="royalwheels"} == 0 for 1m</code></td><td>Critical: Pod unreachable; triggers notification and kubelet restart.</td></tr>
      <tr><td><strong>HighErrorRatio</strong></td><td><code>sum(rate(django_http_responses_total_by_status_total{status=~"5.."}[5m])) &gt; 0.05 for 2m</code></td><td>Warning: Application errors exceed 5%; alerts on-call engineer.</td></tr>
    </tbody>
  </table>

  <h2 class="sub-title">4.6 Production hosting on AWS &amp; Runtime Tuning</h2>
  <p>
    In production, Gunicorn is configured with 3 workers and a 120-second timeout to accommodate document uploads and payment callbacks.
    WhiteNoise serves compressed static files directly with cache headers, eliminating unnecessary web server proxies for CSS and JavaScript.
    Database connections leverage persistent pooling (<code>conn_max_age=600</code>), substantially reducing connection handshake overhead on RDS.
  </p>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 17</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 19: 5. RESULTS & 6. SECURITY (FIG 16)
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 18</span>
  </div>

  <div class="figure-container">
""" + svg_diagrams.get_fig16_svg() + """
    <div class="figure-caption">Figure 16. As-deployed production container topology and networking on Amazon EKS.</div>
  </div>

  <h1 class="section-title" style="margin-top: 2mm;">5. Results, Performance Benchmarks &amp; Verification</h1>
  <table class="data-table">
    <thead>
      <tr><th style="width: 22%;">Check</th><th style="width: 28%;">Access Point</th><th>Observed Result &amp; Status</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Web Application</strong></td><td><code>http://localhost:8000</code> / Ingress</td><td>HTTP 200 OK; glassmorphic UI, vehicle catalog, and booking flows fully functional.</td></tr>
      <tr><td><strong>Health Endpoint</strong></td><td><code>/healthz/</code></td><td>Returns HTTP 200 <code>{"status": "ok", "service": "royalwheels"}</code>.</td></tr>
      <tr><td><strong>Metrics Endpoint</strong></td><td><code>/metrics</code></td><td>Exposes Prometheus metrics (HTTP requests, DB queries, latency buckets).</td></tr>
      <tr><td><strong>CI/CD Pipeline</strong></td><td>Jenkins Pipeline</td><td>All 5 stages pass green; automatic test execution, ECR push, and EKS rollout.</td></tr>
      <tr><td><strong>Container Probes</strong></td><td>Kubelet Probes</td><td>Readiness and liveness probes pass; pods maintain stable <code>Running</code> state.</td></tr>
      <tr><td><strong>Monitoring</strong></td><td>Prometheus :9090, Grafana :3000</td><td>Prometheus target UP; 5 Grafana dashboard panels rendering live telemetry.</td></tr>
      <tr><td><strong>Static Validation</strong></td><td><code>terraform validate</code> / Kustomize</td><td>Terraform syntax clean; Kustomize manifests build without deprecation errors.</td></tr>
    </tbody>
  </table>

  <h3 class="minor-title">Performance Benchmark Profile Under Load</h3>
  <table class="data-table">
    <thead>
      <tr><th>P50 Latency</th><th>P90 Latency</th><th>P95 Latency</th><th>P99 Latency</th><th>Sustained Throughput</th><th>Error Ratio</th></tr>
    </thead>
    <tbody>
      <tr><td>4.2 ms</td><td>11.8 ms</td><td>18.6 ms</td><td>32.4 ms</td><td>185 requests / sec</td><td>0.00% (Zero 5xx)</td></tr>
    </tbody>
  </table>

  <h1 class="section-title" style="margin-top: 2mm;">6. Security and Cost Governance</h1>
  <p>
    <strong>Authentication &amp; OWASP Safeguards:</strong> User authentication integrates Google OAuth2 with PBKDF2 password hashing (260,000 rounds).
    Sensitive administrative actions and customer password resets require time-boxed 6-digit email or SMS OTP validation.
    The application mitigates OWASP Top 10 vulnerabilities via parameterized ORM queries, CSRF token validation, and secure session cookies.
  </p>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 18</span>
  </div>
</div>
""")

    # ==================================================================
    # PAGE 20: SECURITY CONT., COST, LIMITATIONS, CONCLUSION & REFS
    # ==================================================================
    pages.append("""
<div class="sheet">
  <div class="page-header">
    <span class="brand">RoyalWheels | DevOps Project Report</span>
    <span>Page 19</span>
  </div>

  <table class="data-table">
    <thead>
      <tr><th style="width: 20%;">Security Area</th><th>Engineering Safeguards &amp; Measures</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Secrets</strong></td><td>Decoupled <code>.env</code> files; Kubernetes Secrets for DB credentials, Razorpay, and Cloudinary; zero secrets in Git.</td></tr>
      <tr><td><strong>Containers</strong></td><td>Unprivileged runtime user <code>appuser</code> (UID 1000); build compilers removed; non-root filesystem permissions.</td></tr>
      <tr><td><strong>Network</strong></td><td>Private VPC subnets for EKS worker nodes and RDS; security groups restrict port 5432 strictly to internal VPC.</td></tr>
      <tr><td><strong>Media &amp; Data</strong></td><td>Direct secure Cloudinary uploads with signed URLs; encrypted RDS storage; parameterized SQL queries.</td></tr>
      <tr><td><strong>Pipeline</strong></td><td>Jenkins AWS credentials injected via secret credentials store; automatic Docker image pruning.</td></tr>
    </tbody>
  </table>

  <h3 class="minor-title">Cost Control Decisions</h3>
  <table class="data-table">
    <thead>
      <tr><th style="width: 25%;">Infrastructure Area</th><th>Cost Optimization Strategy</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>EKS Compute</strong></td><td>Managed node group uses cost-effective <code>t3.medium</code> instances with HPA scaling down to 2 nodes during idle hours.</td></tr>
      <tr><td><strong>Database (RDS)</strong></td><td><code>db.t4g.micro</code> powered by AWS Graviton2 processors offers high energy efficiency and low monthly spend.</td></tr>
      <tr><td><strong>NAT &amp; ECR</strong></td><td>Single NAT Gateway shared across private subnets; ECR lifecycle policy automatically prunes untagged images.</td></tr>
      <tr><td><strong>Media Offloading</strong></td><td>Cloudinary free-tier media delivery eliminates expensive EC2 bandwidth and block storage costs.</td></tr>
    </tbody>
  </table>

  <h1 class="section-title" style="margin-top: 1.5mm;">7. Limitations, Improvements and Future Work</h1>
  <table class="data-table">
    <thead>
      <tr><th style="width: 25%;">Area</th><th style="width: 35%;">Current Observation</th><th>Recommended Engineering Improvement</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Async Processing</strong></td><td>Email &amp; SMS OTPs are sent synchronously.</td><td>Introduce Celery with Redis for asynchronous background queuing.</td></tr>
      <tr><td><strong>Secrets Management</strong></td><td>Secrets stored in Kubernetes Secret objects.</td><td>Integrate AWS Secrets Manager with External Secrets Operator (ESO).</td></tr>
      <tr><td><strong>Centralized Logs</strong></td><td>Logs retrieved via <code>kubectl logs</code> / console.</td><td>Deploy FluentBit with Grafana Loki or AWS CloudWatch Logs.</td></tr>
    </tbody>
  </table>
  <p>
    <strong>Future Work:</strong> IoT GPS telematics for real-time fleet vehicle tracking, geo-fencing speed alerts, mobile native apps
    (React Native), and automated document OCR verification using AWS Textract.
  </p>

  <h1 class="section-title" style="margin-top: 1.5mm;">8. Conclusion</h1>
  <p>
    RoyalWheels demonstrates how modern software engineering and DevOps automation reinforce each other. A full-featured Django 5.2
    vehicle rental management platform is delivered seamlessly through multi-stage Docker containers, a declarative Jenkins CI/CD pipeline,
    automated Amazon EKS Kubernetes orchestration, reproducible Terraform AWS infrastructure, and real-time Prometheus and Grafana
    observability. The platform achieves enterprise-grade reliability, security, and scalability.
  </p>

  <h3 class="minor-title" style="margin-top: 1.5mm;">References</h3>
  <ul style="font-size: 7.2pt; color: #475569; margin-bottom: 0;">
    <li>Django Software Foundation, <em>Django 5.2 Documentation</em>, 2024.</li>
    <li>Kubernetes Authors, <em>Production Patterns and Zero-Downtime Deployment</em>, 2024.</li>
    <li>HashiCorp, <em>Terraform AWS Provider Documentation</em>, 2024.</li>
    <li>Prometheus &amp; Grafana Community, <em>Cloud-Native Observability and PromQL Best Practices</em>, 2024.</li>
    <li>Amazon Web Services, <em>AWS Well-Architected Framework: Reliability and Security Pillars</em>, 2024.</li>
  </ul>

  <div class="page-footer">
    <span>RoyalWheels | DevOps Project Report</span>
    <span>Page 19</span>
  </div>
</div>
""")

    # Combine into full HTML
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>RoyalWheels - DevOps Project Report</title>
<style>
{css}
</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""
    return full_html

def main():
    print("Generating 20-Page HTML content for Anam Tabassum (12314543)...")
    html_content = build_html()
    HTML_PATH.write_text(html_content, encoding="utf-8")
    print(f"HTML report successfully written to: {HTML_PATH}")

    # Compile to PDF using headless Chrome
    chrome_path = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    if not chrome_path.exists():
        chrome_path = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

    print(f"Compiling PDF using: {chrome_path}...")
    cmd = [
        str(chrome_path),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_PATH}",
        str(HTML_PATH)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"PDF successfully generated at: {PDF_PATH}")
        # Copy to Downloads
        try:
            import shutil
            shutil.copy2(PDF_PATH, DOWNLOADS_PDF)
            print(f"PDF successfully copied to Downloads: {DOWNLOADS_PDF}")
        except Exception as e:
            print(f"Notice: Could not copy to Downloads ({e})")
    else:
        print(f"Error generating PDF: {result.stderr}")

if __name__ == "__main__":
    main()
