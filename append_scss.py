import sys

new_styles = """
/* ==========================================================================
   LEFT SIDEBAR & TOGGLE STYLES
   ========================================================================== */

.desktop-sidebar-toggle {
  background: transparent;
  border: none;
  color: $color-primary;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;

  &:hover {
    background: rgba($color-primary, 0.1);
    transform: scale(1.05);
  }
}

.sidebar-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100vh;
  background: rgba(#130314, 0.6);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  z-index: 1000;
  opacity: 0;
  visibility: hidden;
  transition: all 0.4s ease;

  &.active {
    opacity: 1;
    visibility: visible;
  }
}

.left-sidebar {
  position: fixed;
  top: 0;
  left: -340px;
  width: 340px;
  height: 100vh;
  background: rgba(255, 255, 255, 0.98);
  backdrop-filter: blur(20px);
  z-index: 1001;
  box-shadow: 20px 0 50px rgba(#130314, 0.15);
  transition: left 0.5s cubic-bezier(0.77, 0, 0.175, 1);
  display: flex;
  flex-direction: column;
  overflow-y: auto;

  &.active {
    left: 0;
  }

  .sidebar-header {
    padding: 1.8rem 1.5rem;
    border-bottom: 1px solid rgba($color-primary, 0.08);
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: linear-gradient(180deg, rgba(255, 255, 255, 1) 0%, rgba(255, 255, 255, 0) 100%);

    .logo-area {
      display: flex;
      align-items: center;
      gap: 0.8rem;
      text-decoration: none;
    }

    .logo-mark {
      width: 44px;
      height: 44px;
      border-radius: 14px;
      background: linear-gradient(135deg, $color-primary, #a832b0);
      color: $color-white;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 900;
      font-size: 0.9rem;
      box-shadow: 0 8px 20px rgba($color-primary, 0.25);
    }

    .logo-text {
      font-size: 1.3rem;
      font-weight: 800;
      line-height: 1;
    }

    .sidebar-close {
      background: rgba(0, 0, 0, 0.04);
      border: none;
      color: $color-dark;
      cursor: pointer;
      padding: 0.5rem;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);

      &:hover {
        background: #fce8e8;
        color: #d32f2f;
        transform: rotate(90deg) scale(1.1);
      }
    }
  }

  .sidebar-content {
    padding: 1.5rem;
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 2.5rem;
  }

  .sidebar-title {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: #999;
    margin-bottom: 1rem;
    font-weight: 800;
    padding-left: 0.5rem;
  }

  .sidebar-nav {
    display: flex;
    flex-direction: column;
    gap: 0.3rem;

    .sidebar-link {
      text-decoration: none;
      color: $color-dark;
      font-weight: 700;
      font-size: 1.05rem;
      padding: 0.85rem 1.2rem;
      border-radius: 14px;
      transition: all 0.3s ease;
      display: flex;
      align-items: center;
      border: 1px solid transparent;

      &:hover {
        background: linear-gradient(90deg, rgba($color-primary, 0.06), transparent);
        color: $color-primary;
        transform: translateX(8px);
        border-color: rgba($color-primary, 0.1);
      }
    }
  }

  .sidebar-quicklinks {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;

    .sidebar-chip {
      text-decoration: none;
      color: #444;
      background: #f6f5f7;
      padding: 0.8rem 1.2rem;
      border-radius: 12px;
      font-size: 0.95rem;
      font-weight: 600;
      transition: all 0.3s cubic-bezier(0.23, 1, 0.32, 1);
      border: 1px solid rgba(0,0,0,0.03);

      &:hover {
        background: linear-gradient(135deg, $color-brand-yellow, #ffd54f);
        color: $color-dark;
        transform: translateX(8px);
        box-shadow: 0 4px 15px rgba($color-brand-yellow, 0.3);
      }
    }
  }

  .sidebar-footer {
    margin-top: auto;
    padding-top: 1rem;
  }
}
"""

with open('./css/main.scss', 'a') as f:
    f.write(new_styles)
