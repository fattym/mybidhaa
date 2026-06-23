import sys

new_js = """document.addEventListener("DOMContentLoaded", () => {
  gsap.registerPlugin(ScrollTrigger);

  // --- 1. Loading Screen & Init ---
  const preloader = document.getElementById("preloader");
  const preloaderProgress = document.getElementById("preloaderProgress");
  const preloaderText = document.getElementById("preloaderText");

  let progress = 0;
  const loadInterval = setInterval(() => {
    progress += Math.floor(Math.random() * 10) + 5;
    if (progress >= 100) {
      progress = 100;
      clearInterval(loadInterval);
      
      gsap.to(preloaderProgress, {
        width: "100%",
        duration: 0.2,
        onComplete: () => {
          if(preloaderText) preloaderText.innerText = "100%";
          gsap.to(preloader, {
            yPercent: -100,
            duration: 0.8,
            ease: "power4.inOut",
            delay: 0.2,
            onComplete: () => {
                if(preloader) preloader.style.display = 'none';
                initExperience();
            }
          });
        }
      });
    } else {
      gsap.to(preloaderProgress, { width: progress + "%", duration: 0.1 });
      if(preloaderText) preloaderText.innerText = progress + "%";
    }
  }, 60);

  function initExperience() {
    // --- 2. Text Scramble Effect ---
    const heroHeading = document.querySelector(".hero-section h1");
    if (heroHeading) {
      const originalText = heroHeading.innerText;
      const chars = "!<>-_\\\\/[]{}—=+*^?#_";
      let iteration = 0;
      
      const scrambleInterval = setInterval(() => {
        heroHeading.innerText = originalText
          .split("")
          .map((letter, index) => {
            if (index < Math.floor(iteration)) return originalText[index];
            return chars[Math.floor(Math.random() * chars.length)];
          })
          .join("");
        
        if (iteration >= originalText.length) {
          clearInterval(scrambleInterval);
          heroHeading.innerText = originalText;
          runHeroAnimations();
        }
        iteration += 1 / 2;
      }, 30);
    } else {
      runHeroAnimations();
    }
  }

  function runHeroAnimations() {
    // SplitType for Hero H1
    let heroTitle = null;
    const heroHeading = document.querySelector(".hero-section h1");
    if(heroHeading) {
        heroTitle = new SplitType(".hero-section h1", { types: "words, chars" });
    }

    const heroTl = gsap.timeline({ defaults: { ease: "power4.out" } });

    heroTl.from(".main-header", { y: -100, opacity: 0, duration: 1.2 });
    
    if(heroTitle && heroTitle.chars) {
        heroTl.from(heroTitle.chars, { y: 100, rotateX: -90, opacity: 0, stagger: 0.02, duration: 1 }, "-=0.8");
    }
    
    heroTl.from(".hero-copy p", { y: 30, opacity: 0, duration: 0.8 }, "-=0.6")
      .from(".hero-values span", { y: 20, opacity: 0, stagger: 0.1, duration: 0.6 }, "-=0.45")
      .from(".hero-buttons .btn", { y: 20, opacity: 0, stagger: 0.15, duration: 0.8 }, "-=0.35");
      
    initScrollTriggers();
  }

  function initScrollTriggers() {
      // ABOUT SECTION REVEAL
      gsap.from(".about-card", {
        scrollTrigger: { trigger: ".about-card", start: "top 80%" },
        y: 50, opacity: 0, duration: 1.2, ease: "power3.out", stagger: 0.2,
      });

      // JOURNEY ANIMATION
      gsap.from(".journey-card", {
        scrollTrigger: { trigger: ".journey-section", start: "top 70%" },
        y: 30, opacity: 0, stagger: 0.12, duration: 0.9, ease: "power2.out",
      });

      // MARKETPLACE GRID
      gsap.from(".bento-card", {
        scrollTrigger: { trigger: ".marketplace-section", start: "top 75%" },
        y: 40, opacity: 0, stagger: 0.12, duration: 0.9, ease: "power2.out",
      });

      // VALUE PROPOSITION
      gsap.from(".value-card", {
        scrollTrigger: { trigger: ".value-section", start: "top 78%" },
        y: 30, opacity: 0, stagger: 0.12, duration: 0.8, ease: "power2.out",
      });

      // PRODUCT CARDS ANIMATION
      gsap.from(".product-card", {
        scrollTrigger: { trigger: ".products-section", start: "top 75%" },
        y: 60, opacity: 0, stagger: 0.15, duration: 1, ease: "power3.out",
      });

      // USER JOURNEY + ECOSYSTEM ANIMATION
      gsap.from(".tour-card, .leader-card", {
        scrollTrigger: { trigger: ".journey-section", start: "top 72%" },
        y: 35, opacity: 0, stagger: 0.12, duration: 0.9, ease: "power2.out",
      });

      gsap.from(".partners-wall span", {
        scrollTrigger: { trigger: ".about-extended", start: "top 72%" },
        y: 20, opacity: 0, stagger: 0.08, duration: 0.75, ease: "power2.out",
      });

      // CONTACT SECTION REVEAL
      gsap.from(".contact-info, .contact-form-wrapper", {
        scrollTrigger: { trigger: ".contact-section", start: "top 70%" },
        y: 50, opacity: 0, stagger: 0.3, duration: 1.2, ease: "power3.out",
      });
      
      // Fallback for any generic section title that isn't handled
      gsap.utils.toArray('.section-title').forEach(title => {
          gsap.from(title, {
              scrollTrigger: { trigger: title, start: "top 85%" },
              y: 40, opacity: 0, duration: 1, ease: "power3.out"
          });
      });
  }

  // --- 3. Scroll Progress Bar ---
  const scrollProgressBar = document.getElementById("scrollProgressBar");
  window.addEventListener("scroll", () => {
    const scrollPx = document.documentElement.scrollTop || document.body.scrollTop;
    const winHeightPx = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const scrolled = `${(scrollPx / winHeightPx) * 100}%`;
    if(scrollProgressBar) scrollProgressBar.style.width = scrolled;
  });

  // --- 4. 3D Tilt Cards ---
  const tiltCards = document.querySelectorAll(".bento-card, .product-card, .value-card, .journey-card, .about-card");
  tiltCards.forEach(card => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      
      const rotateX = ((y - centerY) / centerY) * -10; // Max rotation 10deg
      const rotateY = ((x - centerX) / centerX) * 10;

      gsap.to(card, {
        rotateX: rotateX,
        rotateY: rotateY,
        transformPerspective: 1000,
        ease: "power2.out",
        duration: 0.4
      });
    });

    card.addEventListener("mouseleave", () => {
      gsap.to(card, {
        rotateX: 0,
        rotateY: 0,
        ease: "elastic.out(1, 0.3)",
        duration: 1.2
      });
    });
  });

  // --- 5. Magnetic Buttons ---
  const magneticBtns = document.querySelectorAll(".btn");
  magneticBtns.forEach(btn => {
    btn.addEventListener("mousemove", (e) => {
      const rect = btn.getBoundingClientRect();
      const x = e.clientX - rect.left - rect.width / 2;
      const y = e.clientY - rect.top - rect.height / 2;

      gsap.to(btn, {
        x: x * 0.4,
        y: y * 0.4,
        duration: 0.4,
        ease: "power2.out"
      });
    });

    btn.addEventListener("mouseleave", () => {
      gsap.to(btn, {
        x: 0,
        y: 0,
        duration: 0.7,
        ease: "elastic.out(1, 0.3)"
      });
    });
  });

  // --- 6. Particle Burst ---
  const colors = ["#7a1c80", "#f9ce0f", "#10b981", "#f59e0b"];
  document.addEventListener("click", (e) => {
    const numParticles = 12;
    for (let i = 0; i < numParticles; i++) {
      const particle = document.createElement("div");
      particle.classList.add("particle");
      document.body.appendChild(particle);

      const size = Math.random() * 8 + 4;
      particle.style.width = `${size}px`;
      particle.style.height = `${size}px`;
      particle.style.background = colors[Math.floor(Math.random() * colors.length)];
      particle.style.left = `${e.clientX}px`;
      particle.style.top = `${e.clientY}px`;

      const angle = Math.random() * Math.PI * 2;
      const velocity = 40 + Math.random() * 80;
      const x = Math.cos(angle) * velocity;
      const y = Math.sin(angle) * velocity;

      gsap.to(particle, {
        x: x,
        y: y,
        opacity: 0,
        duration: 0.6 + Math.random() * 0.4,
        ease: "power3.out",
        onComplete: () => {
          particle.remove();
        }
      });
    }
  });

  // --- 7. Glitch Hover Data Setup ---
  document.querySelectorAll(".section-title h2").forEach(el => {
    el.classList.add("glitch-hover");
    el.setAttribute("data-text", el.innerText);
  });

  // PARALLAX FOR BACKGROUND ORBS
  document.addEventListener("mousemove", (e) => {
    const { clientX, clientY } = e;
    const xPos = (clientX / window.innerWidth - 0.5) * 40;
    const yPos = (clientY / window.innerHeight - 0.5) * 40;

    gsap.to(".orb-primary", { x: xPos, y: yPos, duration: 2, ease: "power2.out" });
    gsap.to(".orb-secondary", { x: -xPos, y: -yPos, duration: 2, ease: "power2.out" });
  });

  // HEADER SCROLL EFFECT
  const header = document.querySelector(".main-header");
  window.addEventListener("scroll", () => {
    if (window.scrollY > 50) {
      if(header) header.classList.add("scrolled");
    } else {
      if(header) header.classList.remove("scrolled");
    }
  });

});
"""

with open('./js/main.js', 'w') as f:
    f.write(new_js)
print("Updated js/main.js")
