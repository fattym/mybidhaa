import re

with open('./css/main.scss', 'r') as f:
    lines = f.readlines()

# The first .main-header is from line 320 to 401. Let's verify by checking the content.
# We will just look for the block starting with '// Main Header Navigation\n.main-header {'
# and delete until its closing brace.
content = "".join(lines)

# Remove the first block (we can just find the first .main-header block)
# Actually, since we know exact line numbers, we can just edit the list of lines.
# But it's safer to use regex or string replace if we want to be robust.

def replace_first_main_header(text):
    pattern = r"// Main Header Navigation\n\.main-header \{.*?(?=\n\}\n)\n\}\n"
    return re.sub(pattern, "", text, count=1, flags=re.DOTALL)

def replace_second_main_header(text):
    # Find the remaining .main-header { ... } that is at root level
    pattern = r"\n\.main-header \{.*?(?=\n\}\n\n\.hero-section \{)\n\}\n"
    
    new_header = """
.main-header {
  padding: 0;
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(24px) saturate(180%);
  -webkit-backdrop-filter: blur(24px) saturate(180%);
  border-bottom: 1px solid rgba(255, 255, 255, 0.4);
  box-shadow: 0 10px 40px -10px rgba(0, 0, 0, 0.08);
  transition: all 0.4s ease;

  .header-flex {
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
    align-items: stretch;
    padding: 1.25rem 0 1.5rem;
  }

  .header-topbar {
    background: linear-gradient(90deg, $color-dark, #1a0a1f);
    color: rgba($color-white, 0.9);
    font-size: 0.85rem;
    letter-spacing: 0.02em;

    .topbar-inner {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 1rem;
      flex-wrap: wrap;
      padding: 0.6rem 0;
    }
  }

  .shipping-alert {
    color: $color-brand-yellow;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    font-size: 0.8rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
    
    &::before {
      content: '✨';
      font-size: 1rem;
    }
  }

  .topbar-links {
    display: flex;
    align-items: center;
    gap: 1.5rem;
    flex-wrap: wrap;

    a {
      color: rgba($color-white, 0.85);
      text-decoration: none;
      transition: color 0.3s ease;
      font-weight: 500;

      &:hover {
        color: $color-brand-yellow;
      }
    }
  }

  .locale-picker {
    display: inline-flex;
    gap: 0.6rem;
    align-items: center;
    padding: 0.4rem 0.8rem;
    border-radius: 20px;
    background: rgba($color-white, 0.1);
    backdrop-filter: blur(10px);
    border: 1px solid rgba($color-white, 0.1);
    font-weight: 600;
    cursor: pointer;
    transition: background 0.3s ease;

    &:hover {
      background: rgba($color-white, 0.2);
    }
  }

  .header-main-row {
    display: grid;
    grid-template-columns: minmax(260px, auto) minmax(0, 1fr) auto;
    gap: 2rem;
    align-items: center;
  }

  .brand-area {
    text-decoration: none;
    color: inherit;
    display: flex;
    align-items: center;
    gap: 1.2rem;
    transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);

    &:hover {
      transform: scale(1.02);
    }
  }

  .logo-mark {
    width: 56px;
    height: 56px;
    border-radius: 20px;
    background: linear-gradient(135deg, $color-primary, #a832b0);
    color: $color-white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 900;
    letter-spacing: 0.05em;
    box-shadow: 0 10px 24px rgba($color-primary, 0.3), inset 0 2px 4px rgba(255, 255, 255, 0.3);
    position: relative;
    overflow: hidden;

    &::after {
      content: '';
      position: absolute;
      top: -50%;
      left: -50%;
      width: 200%;
      height: 200%;
      background: linear-gradient(to right, rgba(255,255,255,0) 0%, rgba(255,255,255,0.3) 50%, rgba(255,255,255,0) 100%);
      transform: rotate(45deg);
      transition: all 0.6s ease;
      opacity: 0;
    }

    .logo-initials {
      font-size: 1.2rem;
      z-index: 2;
    }
  }

  .brand-area:hover .logo-mark::after {
    opacity: 1;
    transform: rotate(45deg) translate(50%, 50%);
  }

  .brand-copy {
    display: flex;
    flex-direction: column;
    gap: 0.1rem;
  }

  .logo-text {
    font-size: 1.8rem;
    font-weight: 800;
    letter-spacing: -0.5px;
    line-height: 1.1;
  }

  .brand-tagline {
    font-size: 0.85rem;
    color: #666;
    font-weight: 600;
  }

  .search-bar {
    display: grid;
    grid-template-columns: 180px minmax(0, 1fr) auto;
    gap: 0;
    align-items: center;
    background: rgba(255, 255, 255, 0.8);
    border: 2px solid transparent;
    border-radius: 999px;
    padding: 0.4rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.03), inset 0 2px 5px rgba(0, 0, 0, 0.02);
    transition: all 0.4s cubic-bezier(0.23, 1, 0.32, 1);
    position: relative;

    &:focus-within {
      background: #fff;
      border-color: rgba($color-primary, 0.3);
      box-shadow: 0 8px 25px rgba($color-primary, 0.15);
      transform: translateY(-2px);
    }

    select {
      appearance: none;
      border: 0;
      background: transparent;
      padding: 0.8rem 1.2rem;
      font-weight: 600;
      color: $color-dark;
      cursor: pointer;
      border-right: 1px solid rgba(0,0,0,0.08);
      border-radius: 999px 0 0 999px;
      
      &:focus {
        outline: none;
      }
    }

    input {
      border: 0;
      background: transparent;
      padding: 0.8rem 1.5rem;
      font: inherit;
      color: $color-dark;

      &::placeholder {
        color: #999;
        font-weight: 500;
      }

      &:focus {
        outline: none;
      }
    }

    button {
      border-radius: 999px;
      padding: 0.8rem 2rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      box-shadow: 0 4px 15px rgba($color-primary, 0.3);
    }
  }

  .primary-nav {
    justify-content: flex-start;
    gap: 2rem;
    flex-wrap: wrap;
    margin-top: 0.5rem;

    .nav-item {
      text-decoration: none;
      color: $color-dark;
      font-weight: 700;
      font-size: 1.05rem;
      position: relative;
      padding: 0.5rem 0;
      transition: color 0.3s ease;

      &::after {
        content: "";
        position: absolute;
        bottom: -2px;
        left: 0;
        width: 100%;
        height: 3px;
        background: linear-gradient(90deg, $color-primary, $color-brand-yellow);
        border-radius: 2px;
        transform: scaleX(0);
        transform-origin: right;
        transition: transform 0.4s cubic-bezier(0.86, 0, 0.07, 1);
      }

      &:hover {
        color: $color-primary;
        &::after {
          transform: scaleX(1);
          transform-origin: left;
        }
      }
    }
  }

  .nav-quicklinks {
    display: flex;
    gap: 0.8rem;
    flex-wrap: wrap;
    align-items: center;
    padding: 0.5rem 0 0;
  }

  .nav-chip {
    display: inline-flex;
    align-items: center;
    padding: 0.5rem 1.2rem;
    border-radius: 999px;
    background: #fff;
    border: 1px solid rgba(0, 0, 0, 0.06);
    color: #444;
    text-decoration: none;
    font-size: 0.9rem;
    font-weight: 700;
    transition: all 0.3s cubic-bezier(0.23, 1, 0.32, 1);
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.02);

    &:hover {
      background: linear-gradient(135deg, $color-primary, #a832b0);
      color: #fff;
      border-color: transparent;
      transform: translateY(-2px);
      box-shadow: 0 6px 15px rgba($color-primary, 0.25);
    }
  }

  .header-cta {
    margin-left: auto;
    border-radius: 999px;
    padding: 0.8rem 2rem;
    box-shadow: 0 8px 20px rgba($color-primary, 0.25);
    transition: all 0.3s ease;
    
    &:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 25px rgba($color-primary, 0.35);
    }
  }

  .mobile-menu {
    display: none;
  }

  .hamburger {
    display: none;
  }
}
"""
    return re.sub(pattern, "\n" + new_header + "\n", text, count=1, flags=re.DOTALL)

try:
    content = replace_first_main_header(content)
    content = replace_second_main_header(content)
    with open('./css/main.scss', 'w') as f:
        f.write(content)
    print("Success")
except Exception as e:
    print("Error:", e)
