import sys

with open('index.html', 'r') as f:
    html = f.read()

preloader_html = """
    <!-- Scroll Progress Bar -->
    <div class="scroll-progress-bar" id="scrollProgressBar"></div>

    <!-- Preloader -->
    <div class="preloader" id="preloader">
      <div class="preloader-content">
        <div class="preloader-logo">MB</div>
        <div class="preloader-track">
          <div class="preloader-progress" id="preloaderProgress"></div>
        </div>
        <div class="preloader-text" id="preloaderText">0%</div>
      </div>
    </div>
"""

# Check if preloader is already injected
if "id=\"preloader\"" not in html:
    html = html.replace("<body>", "<body>\n" + preloader_html)
    with open('index.html', 'w') as f:
        f.write(html)
    print("Injected HTML successfully.")
else:
    print("HTML already injected.")
