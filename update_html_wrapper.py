import sys

with open('./index.html', 'r') as f:
    html = f.read()

old_logo_area = """<div class="header-main-row">
          <button class="desktop-sidebar-toggle" id="sidebarToggle" aria-label="Toggle Navigation">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="3" y1="12" x2="21" y2="12"></line>
              <line x1="3" y1="6" x2="21" y2="6"></line>
              <line x1="3" y1="18" x2="21" y2="18"></line>
            </svg>
          </button>
          <a class="logo-area brand-area" href="#home">"""

new_logo_area = """<div class="header-main-row">
          <div class="brand-area-wrapper" style="display:flex; align-items:center; gap: 1rem;">
            <button class="desktop-sidebar-toggle" id="sidebarToggle" aria-label="Toggle Navigation">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="3" y1="12" x2="21" y2="12"></line>
                <line x1="3" y1="6" x2="21" y2="6"></line>
                <line x1="3" y1="18" x2="21" y2="18"></line>
              </svg>
            </button>
            <a class="logo-area brand-area" href="#home" style="margin-bottom:0;">"""

html = html.replace(old_logo_area, new_logo_area)

with open('./index.html', 'w') as f:
    f.write(html)
print("Wrapped logo in brand-area-wrapper")
