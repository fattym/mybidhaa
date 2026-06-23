import sys
import re

with open('./index.html', 'r') as f:
    html = f.read()

# 1. Insert Sidebar Toggle next to the logo
old_logo_area = """<div class="header-main-row">
          <a class="logo-area brand-area" href="#home">"""
new_logo_area = """<div class="header-main-row">
          <button class="desktop-sidebar-toggle" id="sidebarToggle" aria-label="Toggle Navigation">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="3" y1="12" x2="21" y2="12"></line>
              <line x1="3" y1="6" x2="21" y2="6"></line>
              <line x1="3" y1="18" x2="21" y2="18"></line>
            </svg>
          </button>
          <a class="logo-area brand-area" href="#home">"""
html = html.replace(old_logo_area, new_logo_area)

# 2. Add Sidebar HTML before Global Header
old_global_header = """<!-- Global Header -->"""
new_sidebar = """<!-- Left Sidebar -->
    <div class="sidebar-backdrop" id="sidebarBackdrop"></div>
    <aside class="left-sidebar" id="leftSidebar">
      <div class="sidebar-header">
        <div class="logo-area brand-area">
          <div class="logo-container logo-mark">
            <span class="logo-initials">MB</span>
          </div>
          <span class="brand-copy">
            <span class="logo-text"><span class="txt-yellow">My</span><span class="txt-purple">Bidhaa</span></span>
          </span>
        </div>
        <button class="sidebar-close" id="sidebarClose" aria-label="Close Sidebar">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>
      
      <div class="sidebar-content">
        <div class="sidebar-section">
          <h3 class="sidebar-title">Main Menu</h3>
          <nav class="sidebar-nav">
            <a href="#home" class="sidebar-link">Home</a>
            <a href="#shop" class="sidebar-link">Shop</a>
            <a href="#tutors-marketplace" class="sidebar-link">Tutors Marketplace</a>
            <a href="#edtech" class="sidebar-link">EdTech (Software)</a>
            <a href="#edtours" class="sidebar-link">EdTours</a>
            <a href="#about" class="sidebar-link">About Us</a>
            <a href="#contact-us" class="sidebar-link">Contact Us</a>
          </nav>
        </div>

        <div class="sidebar-section">
          <h3 class="sidebar-title">Quick Links</h3>
          <div class="sidebar-quicklinks">
            <a href="#shop" class="sidebar-chip">Academic Resources</a>
            <a href="#shop" class="sidebar-chip">Uniforms</a>
            <a href="#shop" class="sidebar-chip">School Furniture</a>
            <a href="#tutors-marketplace" class="sidebar-chip">Book a Tutor</a>
            <a href="#edtech" class="sidebar-chip">Request Demo</a>
            <a href="#edtours" class="sidebar-chip">Tour Brochure</a>
            <a href="#contact-us" class="sidebar-chip">Bulk Quotes</a>
            <a href="#contact-us" class="sidebar-chip">Support</a>
          </div>
        </div>
        
        <div class="sidebar-footer">
          <a href="#shop" class="btn btn-primary" style="width:100%; display:block; text-align:center;">Shop Now</a>
        </div>
      </div>
    </aside>

    <!-- Global Header -->"""
html = html.replace(old_global_header, new_sidebar)

# 3. Remove primary-nav and nav-quicklinks
pattern = r'<nav class="nav-links primary-nav">[\s\S]*?<div class="nav-quicklinks" aria-label="Quick navigation">[\s\S]*?</div>'
html = re.sub(pattern, '', html)

# 4. Add the toggle script
old_script = """<script src="./js/main.js"></script>"""
new_script = """<script src="./js/main.js"></script>
    <script>
      const sidebarToggle = document.getElementById('sidebarToggle');
      const sidebarClose = document.getElementById('sidebarClose');
      const leftSidebar = document.getElementById('leftSidebar');
      const sidebarBackdrop = document.getElementById('sidebarBackdrop');

      function toggleSidebar() {
        if(leftSidebar) {
            leftSidebar.classList.toggle('active');
            sidebarBackdrop.classList.toggle('active');
            document.body.style.overflow = leftSidebar.classList.contains('active') ? 'hidden' : '';
        }
      }

      if(sidebarToggle) sidebarToggle.addEventListener('click', toggleSidebar);
      if(sidebarClose) sidebarClose.addEventListener('click', toggleSidebar);
      if(sidebarBackdrop) sidebarBackdrop.addEventListener('click', toggleSidebar);
    </script>"""
html = html.replace(old_script, new_script)

with open('./index.html', 'w') as f:
    f.write(html)
print("Updated index.html")
