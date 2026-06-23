import sys

scss_code = """
/* ==========================================================================
   INTERACTIVE & ANIMATION EFFECTS
   ========================================================================== */

/* Preloader */
.preloader {
  position: fixed;
  inset: 0;
  background: #130314;
  z-index: 10000;
  display: flex;
  align-items: center;
  justify-content: center;

  .preloader-content {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 1.5rem;
  }

  .preloader-logo {
    font-size: 3rem;
    font-weight: 900;
    color: transparent;
    background: linear-gradient(135deg, $color-primary, $color-brand-yellow);
    -webkit-background-clip: text;
    background-clip: text;
    letter-spacing: 0.1em;
  }

  .preloader-track {
    width: 240px;
    height: 4px;
    background: rgba(255,255,255,0.1);
    border-radius: 4px;
    overflow: hidden;
  }

  .preloader-progress {
    width: 0%;
    height: 100%;
    background: linear-gradient(90deg, $color-primary, $color-brand-yellow);
  }

  .preloader-text {
    color: $color-white;
    font-weight: 700;
    font-size: 0.9rem;
    letter-spacing: 0.2em;
  }
}

/* Scroll Progress Bar */
.scroll-progress-bar {
  position: fixed;
  top: 0;
  left: 0;
  height: 4px;
  width: 0%;
  background: linear-gradient(90deg, $color-primary, $color-brand-yellow);
  z-index: 9999;
  transform-origin: left;
}

/* Glitch Hover Effect */
.glitch-hover {
  position: relative;
  display: inline-block;
  
  &::before, &::after {
    content: attr(data-text);
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    opacity: 0;
    pointer-events: none;
    background: inherit;
  }

  &:hover::before {
    left: 2px;
    text-shadow: -2px 0 #0ff;
    animation: glitch-anim-1 0.2s linear infinite alternate-reverse;
    opacity: 1;
  }

  &:hover::after {
    left: -2px;
    text-shadow: -2px 0 #f0f;
    animation: glitch-anim-2 0.3s linear infinite alternate-reverse;
    opacity: 1;
  }
}

@keyframes glitch-anim-1 {
  0% { clip-path: inset(20% 0 80% 0); }
  20% { clip-path: inset(60% 0 10% 0); }
  40% { clip-path: inset(40% 0 50% 0); }
  60% { clip-path: inset(80% 0 5% 0); }
  80% { clip-path: inset(10% 0 70% 0); }
  100% { clip-path: inset(30% 0 40% 0); }
}

@keyframes glitch-anim-2 {
  0% { clip-path: inset(10% 0 60% 0); }
  20% { clip-path: inset(30% 0 20% 0); }
  40% { clip-path: inset(70% 0 10% 0); }
  60% { clip-path: inset(20% 0 50% 0); }
  80% { clip-path: inset(90% 0 5% 0); }
  100% { clip-path: inset(40% 0 30% 0); }
}

/* Particles */
.particle {
  position: fixed;
  border-radius: 50%;
  pointer-events: none;
  z-index: 9998;
}

/* Magnetic Buttons base */
.btn {
  will-change: transform;
}

/* Tilt cards */
.bento-card, .product-card, .value-card, .journey-card, .about-card {
  transform-style: preserve-3d;
  will-change: transform;
  perspective: 1000px;
}
"""

with open('./css/main.scss', 'r') as f:
    content = f.read()

if "INTERACTIVE & ANIMATION EFFECTS" not in content:
    with open('./css/main.scss', 'a') as f:
        f.write(scss_code)
    print("Injected SCSS successfully.")
else:
    print("SCSS already injected.")
