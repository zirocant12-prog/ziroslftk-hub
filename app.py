from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Constructions Boys • @ziroslftk</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-base: #eaf0f6;
      --glass-1: rgba(255, 255, 255, 0.74);
      --glass-2: rgba(255, 255, 255, 0.96);
      --border-bright: rgba(255, 255, 255, 0.96);
      --ink-primary: #0a0e17;
      --ink-secondary: #475569;
      --ink-muted: #8695ab;
      --accent-dark: #0a0e17;
      --accent-amber: #f59e0b;
      --accent-sky: #0ea5e9;
      --badge-grad: linear-gradient(135deg, #0a0e17 0%, #1e293b 55%, #f59e0b 100%);
      --ig-grad: linear-gradient(135deg, #f9ce34 0%, #ee2a7b 52%, #6228d7 100%);
      --online-color: #10b981;
      --offline-color: #94a3b8;
      --shadow-card:
        0 16px 38px -16px rgba(10, 14, 23, 0.1),
        0 4px 12px -2px rgba(10, 14, 23, 0.04),
        inset 0 1px 0 0 rgba(255, 255, 255, 0.96);
      --shadow-float:
        0 26px 54px -14px rgba(10, 14, 23, 0.16),
        0 10px 22px -6px rgba(10, 14, 23, 0.06),
        inset 0 1px 0 0 rgba(255, 255, 255, 1);
      --ease-smooth: cubic-bezier(0.22, 1, 0.36, 1);
      --spring-pop: cubic-bezier(0.22, 1.3, 0.36, 1);
      --spring-bounce: cubic-bezier(0.34, 1.56, 0.64, 1);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      background-color: var(--bg-base);
      color: var(--ink-primary);
      min-height: 100vh;
      overflow-x: hidden;
      display: flex;
      justify-content: center;
      padding: 28px 14px 86px;
      position: relative;
    }

    .mesh-bg {
      position: fixed;
      inset: 0;
      z-index: -3;
      background:
        radial-gradient(at 10% 8%, rgba(255, 255, 255, 0.97) 0px, transparent 55%),
        radial-gradient(at 90% 14%, rgba(254, 243, 199, 0.68) 0px, transparent 55%),
        radial-gradient(at 84% 86%, rgba(219, 234, 254, 0.85) 0px, transparent 55%),
        radial-gradient(at 16% 85%, rgba(252, 231, 243, 0.62) 0px, transparent 55%),
        linear-gradient(180deg, #f8fafc 0%, #e6edf6 100%);
    }

    .grid-overlay {
      position: fixed;
      inset: 0;
      z-index: -2;
      pointer-events: none;
      background-image:
        linear-gradient(to right, rgba(10, 14, 23, 0.035) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(10, 14, 23, 0.035) 1px, transparent 1px);
      background-size: 26px 26px;
      mask-image: radial-gradient(circle at 50% 24%, black 22%, transparent 82%);
      -webkit-mask-image: radial-gradient(circle at 50% 24%, black 22%, transparent 82%);
    }

    .cloud {
      position: fixed;
      border-radius: 50%;
      filter: blur(95px);
      z-index: -1;
      pointer-events: none;
      will-change: transform;
    }

    .cloud-1 {
      width: 390px;
      height: 390px;
      top: -90px;
      left: -80px;
      background: rgba(255, 255, 255, 0.92);
      animation: drift1 18s var(--ease-smooth) infinite alternate;
    }

    .cloud-2 {
      width: 350px;
      height: 350px;
      top: 34%;
      right: -95px;
      background: rgba(253, 230, 138, 0.36);
      animation: drift2 22s var(--ease-smooth) infinite alternate;
    }

    .cloud-3 {
      width: 410px;
      height: 410px;
      bottom: -110px;
      left: 8%;
      background: rgba(191, 219, 254, 0.46);
      animation: drift3 20s var(--ease-smooth) infinite alternate;
    }

    @keyframes drift1 {
      0% { transform: translate3d(0, 0, 0) scale(1); }
      100% { transform: translate3d(44px, 34px, 0) scale(1.08); }
    }

    @keyframes drift2 {
      0% { transform: translate3d(0, 0, 0) scale(1); }
      100% { transform: translate3d(-40px, -32px, 0) scale(1.06); }
    }

    @keyframes drift3 {
      0% { transform: translate3d(0, 0, 0) scale(1); }
      100% { transform: translate3d(34px, -40px, 0) scale(1.09); }
    }

    /* SKELETON & SMOOTH IMAGE FADE-IN */
    .skeleton-frame {
      position: relative;
      overflow: hidden;
      background: #e2e8f0;
    }

    .skeleton-frame::before {
      content: "";
      position: absolute;
      inset: 0;
      z-index: 1;
      background: linear-gradient(
        110deg,
        rgba(226, 232, 240, 0.9) 18%,
        rgba(255, 255, 255, 0.96) 38%,
        rgba(226, 232, 240, 0.9) 58%
      );
      background-size: 220% 100%;
      animation: skeletonShimmer 1.35s linear infinite;
      transition: opacity 0.42s var(--ease-smooth), visibility 0.42s ease;
    }

    .skeleton-frame.loaded::before {
      opacity: 0;
      visibility: hidden;
    }

    .smooth-avatar {
      opacity: 0;
      transform: scale(1.08);
      filter: blur(6px);
      transition:
        opacity 0.55s var(--ease-smooth),
        transform 0.65s var(--spring-pop),
        filter 0.5s var(--ease-smooth);
    }

    .smooth-avatar.is-ready {
      opacity: 1;
      transform: scale(1);
      filter: blur(0);
    }

    @keyframes skeletonShimmer {
      0% { background-position: 200% 0; }
      100% { background-position: -200% 0; }
    }

    .container {
      width: 100%;
      max-width: 480px;
    }

    .hero {
      position: relative;
      background: var(--glass-1);
      backdrop-filter: blur(34px) saturate(190%);
      -webkit-backdrop-filter: blur(34px) saturate(190%);
      border: 1.5px solid var(--border-bright);
      border-radius: 32px;
      padding: 28px 20px 24px;
      text-align: center;
      box-shadow: var(--shadow-card);
      overflow: hidden;
      opacity: 0;
      transform: translate3d(0, 22px, 0) scale(0.97);
      animation: cardRise 0.8s var(--spring-pop) forwards;
    }

    .hero::before {
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(130deg, rgba(255,255,255,0.82) 0%, rgba(255,255,255,0.06) 48%, rgba(255,255,255,0.36) 100%);
      pointer-events: none;
    }

    .corner-mark {
      position: absolute;
      width: 14px;
      height: 14px;
      border-color: rgba(10, 14, 23, 0.22);
      border-style: solid;
      pointer-events: none;
    }

    .corner-tl { top: 14px; left: 14px; border-width: 2px 0 0 2px; border-top-left-radius: 5px; }
    .corner-tr { top: 14px; right: 14px; border-width: 2px 2px 0 0; border-top-right-radius: 5px; }
    .corner-bl { bottom: 14px; left: 14px; border-width: 0 0 2px 2px; border-bottom-left-radius: 5px; }
    .corner-br { bottom: 14px; right: 14px; border-width: 0 2px 2px 0; border-bottom-right-radius: 5px; }

    .top-pill {
      position: relative;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 6px 14px;
      border-radius: 999px;
      background: var(--accent-dark);
      color: #ffffff;
      font-size: 10.5px;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 16px;
      box-shadow: 0 8px 18px -6px rgba(10, 14, 23, 0.35);
    }

    .live-ring {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: var(--accent-amber);
      box-shadow: 0 0 0 4px rgba(245, 158, 11, 0.25);
      animation: pulseDot 2.1s ease-in-out infinite;
    }

    @keyframes pulseDot {
      0%, 100% { transform: scale(1); opacity: 1; }
      50% { transform: scale(1.25); opacity: 0.65; }
    }

    .hero-avatar-ring {
      position: relative;
      width: 98px;
      height: 98px;
      margin: 0 auto 14px;
      border-radius: 50%;
      padding: 3.5px;
      background: var(--badge-grad);
      box-shadow: 0 16px 32px -10px rgba(10, 14, 23, 0.28);
      transition: transform 0.6s var(--spring-pop);
    }

    .hero:hover .hero-avatar-ring {
      transform: scale(1.06) rotate(4deg);
    }

    .hero-avatar-inner {
      width: 100%;
      height: 100%;
      border-radius: 50%;
      border: 3px solid #ffffff;
    }

    .hero-avatar-img {
      width: 100%;
      height: 100%;
      border-radius: 50%;
      object-fit: cover;
      display: block;
    }

    .hub-heading-row {
      position: relative;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
    }

    .hub-title {
      font-size: 22px;
      font-weight: 800;
      letter-spacing: -0.03em;
      color: var(--ink-primary);
    }

    .verified-check {
      width: 20px;
      height: 20px;
      color: var(--accent-sky);
      flex-shrink: 0;
      filter: drop-shadow(0 4px 10px rgba(14, 165, 233, 0.28));
    }

    .sub-handle {
      position: relative;
      margin-top: 4px;
      font-size: 12px;
      font-weight: 700;
      color: var(--ink-secondary);
    }

    .bio {
      position: relative;
      margin: 8px auto 0;
      max-width: 340px;
      font-size: 12.5px;
      line-height: 1.5;
      color: var(--ink-secondary);
      font-weight: 500;
    }

    .hero-btns {
      position: relative;
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 8px;
      margin-top: 18px;
    }

    .btn-dark {
      position: relative;
      overflow: hidden;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 10.5px 16px;
      border-radius: 16px;
      background: var(--accent-dark);
      color: #ffffff;
      text-decoration: none;
      font-family: inherit;
      font-size: 12px;
      font-weight: 700;
      border: none;
      cursor: pointer;
      box-shadow: 0 12px 24px -8px rgba(10, 14, 23, 0.34);
      transition: transform 0.45s var(--spring-pop), box-shadow 0.4s ease, background 0.25s ease;
    }

    .btn-dark::after {
      content: "";
      position: absolute;
      top: 0;
      left: -120%;
      width: 60%;
      height: 100%;
      background: linear-gradient(90deg, transparent, rgba(255,255,255,0.28), transparent);
      transform: skewX(-20deg);
      transition: left 0.65s var(--ease-smooth);
    }

    .btn-dark:hover {
      transform: translate3d(0, -2.5px, 0) scale(1.03);
      box-shadow: 0 16px 30px -8px rgba(10, 14, 23, 0.42);
    }

    .btn-dark:hover::after {
      left: 140%;
    }

    .btn-dark:active {
      transform: scale(0.95);
    }

    .btn-light {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 10.5px 13px;
      border-radius: 16px;
      background: rgba(255, 255, 255, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.98);
      color: var(--ink-primary);
      text-decoration: none;
      font-family: inherit;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.45s var(--spring-pop), background 0.25s ease;
    }

    .btn-light:hover {
      background: #ffffff;
      transform: translate3d(0, -2.5px, 0);
    }

    .btn-light:active {
      transform: scale(0.96);
    }

    .controls {
      margin: 18px 0 12px;
      display: flex;
      flex-direction: column;
      gap: 9px;
      opacity: 0;
      transform: translate3d(0, 18px, 0);
      animation: cardRise 0.8s var(--spring-pop) 0.1s forwards;
    }

    .controls-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 0 4px;
    }

    .section-label {
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--ink-secondary);
    }

    .pill-group {
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .count-pill {
      font-size: 11px;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.86);
      border: 1px solid rgba(255, 255, 255, 0.98);
      color: var(--ink-primary);
    }

    .online-pill {
      font-size: 11px;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 999px;
      background: rgba(16, 185, 129, 0.14);
      border: 1px solid rgba(16, 185, 129, 0.28);
      color: #047857;
    }

    .filter-row {
      display: flex;
      gap: 6px;
    }

    .filter-btn {
      flex: 1;
      padding: 8px 8px;
      border-radius: 13px;
      border: 1px solid rgba(255, 255, 255, 0.92);
      background: rgba(255, 255, 255, 0.68);
      backdrop-filter: blur(16px);
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 700;
      color: var(--ink-secondary);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      transition: transform 0.38s var(--spring-pop), background 0.25s ease, color 0.25s ease;
    }

    .filter-btn:hover {
      background: rgba(255, 255, 255, 0.94);
      color: var(--ink-primary);
      transform: translate3d(0, -1.5px, 0);
    }

    .filter-btn.active {
      background: var(--accent-dark);
      color: #ffffff;
      border-color: var(--accent-dark);
    }

    .role-strip {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      scrollbar-width: none;
      padding-bottom: 2px;
    }

    .role-strip::-webkit-scrollbar {
      display: none;
    }

    .role-chip {
      padding: 6px 11px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, 0.94);
      background: rgba(255, 255, 255, 0.65);
      font-family: inherit;
      font-size: 11px;
      font-weight: 700;
      color: var(--ink-secondary);
      cursor: pointer;
      white-space: nowrap;
      transition: transform 0.35s var(--spring-pop), background 0.22s ease, color 0.22s ease;
    }

    .role-chip:hover {
      background: rgba(255, 255, 255, 0.95);
      color: var(--ink-primary);
      transform: translate3d(0, -1px, 0);
    }

    .role-chip.active {
      background: rgba(245, 158, 11, 0.18);
      border-color: rgba(245, 158, 11, 0.45);
      color: #92400e;
    }

    .dot-sm {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      flex-shrink: 0;
    }

    .search-wrap {
      position: relative;
    }

    .search-ico {
      position: absolute;
      left: 14px;
      top: 50%;
      transform: translateY(-50%);
      width: 15px;
      height: 15px;
      color: var(--ink-muted);
      pointer-events: none;
    }

    .search-input {
      width: 100%;
      padding: 11.5px 15px 11.5px 39px;
      border-radius: 18px;
      border: 1.5px solid var(--border-bright);
      background: var(--glass-1);
      backdrop-filter: blur(26px) saturate(180%);
      -webkit-backdrop-filter: blur(26px) saturate(180%);
      font-family: inherit;
      font-size: 13px;
      font-weight: 500;
      color: var(--ink-primary);
      outline: none;
      box-shadow: var(--shadow-card);
      transition: background 0.3s ease, box-shadow 0.4s var(--ease-smooth), border-color 0.3s ease;
    }

    .search-input::placeholder {
      color: var(--ink-muted);
    }

    .search-input:focus {
      background: var(--glass-2);
      border-color: #ffffff;
      box-shadow: var(--shadow-float), 0 0 0 4px rgba(255, 255, 255, 0.55);
    }

    .cards {
      display: flex;
      flex-direction: column;
      gap: 11px;
      opacity: 1;
      transform: translate3d(0, 0, 0);
      transition: opacity 0.22s var(--ease-smooth), transform 0.22s var(--ease-smooth);
    }

    .cards.fading-out {
      opacity: 0;
      transform: translate3d(0, 8px, 0);
    }

    .card {
      position: relative;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 12px 13px;
      border-radius: 23px;
      background: var(--glass-1);
      backdrop-filter: blur(28px) saturate(185%);
      -webkit-backdrop-filter: blur(28px) saturate(185%);
      border: 1.5px solid var(--border-bright);
      box-shadow: var(--shadow-card);
      overflow: hidden;
      opacity: 0;
      transform: translate3d(0, 18px, 0) scale(0.98);
      transition:
        transform 0.45s var(--spring-pop),
        background 0.28s ease,
        box-shadow 0.4s var(--ease-smooth),
        border-color 0.28s ease,
        opacity 0.28s var(--ease-smooth);
      will-change: transform, opacity;
    }

    .card.card-exit {
      opacity: 0 !important;
      transform: translate3d(0, -8px, 0) scale(0.97) !important;
    }

    .card::after {
      content: "";
      position: absolute;
      inset: 0;
      background: radial-gradient(
        320px circle at var(--mx, 50%) var(--my, 50%),
        rgba(255, 255, 255, 0.88),
        transparent 72%
      );
      opacity: 0;
      transition: opacity 0.35s ease;
      pointer-events: none;
    }

    .card:hover {
      background: var(--glass-2);
      transform: translate3d(0, -3px, 0) scale(1.01);
      box-shadow: var(--shadow-float);
      border-color: #ffffff;
    }

    .card:hover::after {
      opacity: 1;
    }

    .card:active {
      transform: scale(0.988);
      transition-duration: 0.1s;
    }

    .card-main {
      position: relative;
      z-index: 2;
      display: flex;
      align-items: center;
      gap: 11px;
      text-decoration: none;
      color: inherit;
      flex: 1 1 175px;
      min-width: 0;
    }

    .avatar-box {
      position: relative;
      width: 48px;
      height: 48px;
      flex-shrink: 0;
      transition: transform 0.45s var(--spring-pop);
    }

    .card:hover .avatar-box {
      transform: scale(1.06) rotate(-3deg);
    }

    .avatar-ring {
      width: 100%;
      height: 100%;
      border-radius: 17px;
      padding: 2px;
      background: var(--ig-grad);
      box-shadow: 0 8px 18px -6px rgba(10, 14, 23, 0.16);
    }

    .avatar-ring.offline-ring {
      background: linear-gradient(135deg, #cbd5e1 0%, #e2e8f0 100%);
    }

    .avatar-inner {
      width: 100%;
      height: 100%;
      border-radius: 15px;
      border: 2px solid #ffffff;
    }

    .avatar-img {
      width: 100%;
      height: 100%;
      border-radius: 13px;
      object-fit: cover;
      display: block;
    }

    .status-badge {
      position: absolute;
      right: -3px;
      bottom: -3px;
      z-index: 3;
      width: 14px;
      height: 14px;
      border-radius: 50%;
      border: 2px solid #ffffff;
      background: var(--online-color);
      box-shadow: 0 2px 6px rgba(16, 185, 129, 0.45);
      transition: background 0.3s ease, box-shadow 0.3s ease;
    }

    .status-badge.offline {
      background: var(--offline-color);
      box-shadow: none;
    }

    .info {
      min-width: 0;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .handle-line {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      min-width: 0;
    }

    .handle-txt {
      font-size: 14px;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--ink-primary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .mini-check {
      width: 14px;
      height: 14px;
      color: var(--accent-sky);
      flex-shrink: 0;
    }

    .meta-line {
      display: flex;
      align-items: center;
      gap: 5px;
      flex-wrap: wrap;
    }

    .status-chip {
      border: none;
      font-family: inherit;
      font-size: 10.5px;
      font-weight: 700;
      padding: 2.5px 8px;
      border-radius: 999px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      white-space: nowrap;
      flex-shrink: 0;
      transition: transform 0.35s var(--spring-pop), background 0.25s ease, color 0.25s ease;
    }

    .status-chip:hover {
      transform: scale(1.04);
    }

    .status-chip.online {
      background: rgba(16, 185, 129, 0.15);
      color: #047857;
    }

    .status-chip.offline {
      background: rgba(148, 163, 184, 0.2);
      color: #475569;
    }

    .vibe-tag {
      font-size: 10.5px;
      font-weight: 700;
      padding: 2.5px 8px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.98);
      color: var(--ink-secondary);
      white-space: nowrap;
    }

    .shift-chip {
      border: 1px solid rgba(10, 14, 23, 0.08);
      background: rgba(10, 14, 23, 0.04);
      font-family: inherit;
      font-size: 10px;
      font-weight: 700;
      padding: 2px 7.5px;
      border-radius: 999px;
      color: var(--ink-secondary);
      cursor: pointer;
      white-space: nowrap;
      transition: transform 0.3s var(--spring-pop), background 0.2s ease, color 0.2s ease;
    }

    .shift-chip:hover {
      background: rgba(245, 158, 11, 0.16);
      color: #92400e;
      transform: scale(1.03);
    }

    .card-actions {
      position: relative;
      z-index: 2;
      display: flex;
      align-items: center;
      gap: 5px;
      flex-shrink: 0;
    }

    .action-pill {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 7px 9px;
      border-radius: 11px;
      border: 1px solid rgba(255, 255, 255, 0.96);
      background: rgba(255, 255, 255, 0.86);
      color: var(--ink-primary);
      text-decoration: none;
      font-family: inherit;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: transform 0.38s var(--spring-pop), background 0.25s ease, color 0.25s ease;
    }

    .action-pill:hover {
      background: #ffffff;
      transform: translate3d(0, -1.5px, 0);
    }

    .action-pill:active {
      transform: scale(0.94);
    }

    .follow-pill {
      display: inline-flex;
      align-items: center;
      gap: 3px;
      padding: 7px 10px;
      border-radius: 11px;
      background: rgba(255, 255, 255, 0.94);
      border: 1px solid #ffffff;
      color: var(--ink-primary);
      text-decoration: none;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
      transition: transform 0.38s var(--spring-pop), background 0.25s ease, color 0.25s ease, border-color 0.25s ease;
    }

    .card:hover .follow-pill {
      background: var(--accent-dark);
      color: #ffffff;
      border-color: var(--accent-dark);
    }

    .follow-pill svg {
      width: 11.5px;
      height: 11.5px;
      transition: transform 0.35s var(--spring-pop);
    }

    .card:hover .follow-pill svg {
      transform: translate(2px, -2px);
    }

    .empty {
      display: none;
      text-align: center;
      padding: 32px 20px;
      border-radius: 24px;
      background: var(--glass-1);
      backdrop-filter: blur(22px);
      border: 1.5px solid var(--border-bright);
      color: var(--ink-secondary);
      font-size: 13px;
      font-weight: 500;
      opacity: 0;
      transition: opacity 0.25s var(--ease-smooth);
    }

    .empty.visible {
      opacity: 1;
    }

    /* MODALS */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      z-index: 80;
      background: rgba(10, 14, 23, 0.44);
      backdrop-filter: blur(16px) saturate(140%);
      -webkit-backdrop-filter: blur(16px) saturate(140%);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.32s var(--ease-smooth);
    }

    .modal-backdrop.open {
      opacity: 1;
      pointer-events: auto;
    }

    .modal-card {
      position: relative;
      width: 100%;
      max-width: 390px;
      max-height: 90vh;
      overflow-y: auto;
      scrollbar-width: none;
      border-radius: 32px;
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(40px) saturate(200%);
      border: 1.5px solid #ffffff;
      box-shadow:
        0 34px 72px -16px rgba(10, 14, 23, 0.34),
        0 12px 28px -8px rgba(10, 14, 23, 0.12),
        inset 0 1px 0 0 #ffffff;
      padding: 22px 18px 20px;
      text-align: center;
      transform: translate3d(0, 34px, 0) scale(0.9);
      opacity: 0;
      transition:
        transform 0.55s var(--spring-bounce),
        opacity 0.35s var(--ease-smooth);
    }

    .modal-card::-webkit-scrollbar {
      display: none;
    }

    .modal-backdrop.open .modal-card {
      transform: translate3d(0, 0, 0) scale(1);
      opacity: 1;
    }

    /* ULTRA INFO MODAL STYLES & ANIMATIONS */
    .info-modal-card {
      overflow: hidden;
      background:
        radial-gradient(circle at 12% 0%, rgba(254, 243, 199, 0.72), transparent 46%),
        radial-gradient(circle at 92% 8%, rgba(219, 234, 254, 0.78), transparent 48%),
        rgba(255, 255, 255, 0.97);
    }

    .info-banner-glow {
      position: absolute;
      top: -65px;
      left: 50%;
      width: 240px;
      height: 130px;
      transform: translateX(-50%);
      background: conic-gradient(from 90deg, #f59e0b, #0ea5e9, #6366f1, #f59e0b);
      filter: blur(42px);
      opacity: 0.24;
      pointer-events: none;
      animation: spinAura 9s linear infinite;
    }

    @keyframes spinAura {
      0% { transform: translateX(-50%) rotate(0deg) scale(1); }
      50% { transform: translateX(-50%) rotate(180deg) scale(1.12); }
      100% { transform: translateX(-50%) rotate(360deg) scale(1); }
    }

    .info-top-bar {
      position: relative;
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 14px;
    }

    .info-tag-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 11px;
      border-radius: 999px;
      background: rgba(10, 14, 23, 0.06);
      border: 1px solid rgba(10, 14, 23, 0.08);
      font-size: 10.5px;
      font-weight: 800;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--ink-primary);
    }

    .modal-close-x {
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 1px solid rgba(10, 14, 23, 0.09);
      background: rgba(255, 255, 255, 0.9);
      color: var(--ink-primary);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: transform 0.35s var(--spring-bounce), background 0.2s ease;
    }

    .modal-close-x:hover {
      background: #0a0e17;
      color: #ffffff;
      transform: rotate(90deg) scale(1.08);
    }

    .info-profile-hero {
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      margin-bottom: 16px;
      opacity: 0;
      transform: translate3d(0, 14px, 0) scale(0.95);
    }

    .modal-backdrop.open .info-profile-hero {
      animation: staggerPop 0.55s var(--spring-bounce) 0.06s forwards;
    }

    .info-avatar-halo {
      position: relative;
      width: 72px;
      height: 72px;
      border-radius: 24px;
      padding: 3px;
      background: var(--badge-grad);
      box-shadow: 0 16px 32px -10px rgba(10, 14, 23, 0.32);
      margin-bottom: 10px;
      transition: transform 0.45s var(--spring-bounce);
    }

    .info-avatar-halo:hover {
      transform: scale(1.08) rotate(-4deg);
    }

    .info-avatar-inner {
      width: 100%;
      height: 100%;
      border-radius: 21px;
      border: 2.5px solid #ffffff;
    }

    .info-avatar-img {
      width: 100%;
      height: 100%;
      border-radius: 19px;
      object-fit: cover;
      display: block;
    }

    .info-name-row {
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .info-title {
      font-size: 18px;
      font-weight: 800;
      letter-spacing: -0.025em;
      color: var(--ink-primary);
    }

    .info-subtitle {
      margin-top: 3px;
      font-size: 11.5px;
      font-weight: 600;
      color: var(--ink-secondary);
    }

    .platform-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      text-align: left;
      margin-bottom: 14px;
    }

    .plat-item {
      position: relative;
      overflow: hidden;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 12px 13px;
      border-radius: 20px;
      background: rgba(255, 255, 255, 0.88);
      border: 1.5px solid rgba(255, 255, 255, 0.98);
      box-shadow:
        0 10px 24px -12px rgba(10, 14, 23, 0.14),
        0 2px 6px rgba(10, 14, 23, 0.04);
      opacity: 0;
      transform: translate3d(0, 18px, 0) scale(0.95);
      transition:
        transform 0.42s var(--spring-bounce),
        box-shadow 0.32s ease,
        background 0.25s ease,
        border-color 0.25s ease;
    }

    .plat-item::before {
      content: "";
      position: absolute;
      inset: 0;
      background: radial-gradient(
        220px circle at var(--px, 50%) var(--py, 50%),
        rgba(255, 255, 255, 0.95),
        transparent 70%
      );
      opacity: 0;
      transition: opacity 0.3s ease;
      pointer-events: none;
    }

    .plat-item:hover {
      transform: translate3d(0, -3px, 0) scale(1.015);
      background: #ffffff;
      box-shadow: 0 18px 34px -12px rgba(10, 14, 23, 0.2);
    }

    .plat-item:hover::before {
      opacity: 1;
    }

    .modal-backdrop.open .plat-item:nth-child(1) {
      animation: staggerPop 0.55s var(--spring-bounce) 0.11s forwards;
    }

    .modal-backdrop.open .plat-item:nth-child(2) {
      animation: staggerPop 0.55s var(--spring-bounce) 0.17s forwards;
    }

    .modal-backdrop.open .plat-item:nth-child(3) {
      animation: staggerPop 0.55s var(--spring-bounce) 0.23s forwards;
    }

    .modal-backdrop.open .plat-item:nth-child(4) {
      animation: staggerPop 0.55s var(--spring-bounce) 0.29s forwards;
    }

    @keyframes staggerPop {
      to {
        opacity: 1;
        transform: translate3d(0, 0, 0) scale(1);
      }
    }

    .plat-left {
      position: relative;
      z-index: 2;
      display: flex;
      align-items: center;
      gap: 11px;
      min-width: 0;
    }

    .plat-logo {
      width: 38px;
      height: 38px;
      border-radius: 13px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      color: #ffffff;
      box-shadow: 0 8px 18px -6px rgba(10, 14, 23, 0.34);
      transition: transform 0.4s var(--spring-bounce);
    }

    .plat-item:hover .plat-logo {
      transform: scale(1.1) rotate(-5deg);
    }

    .plat-meta {
      min-width: 0;
    }

    .plat-name {
      font-size: 10px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--ink-muted);
    }

    .plat-val {
      font-size: 13.5px;
      font-weight: 800;
      color: var(--ink-primary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .plat-sub {
      font-size: 11px;
      font-weight: 600;
      color: var(--ink-secondary);
    }

    .plat-btns {
      position: relative;
      z-index: 2;
      display: flex;
      align-items: center;
      gap: 5px;
      flex-shrink: 0;
    }

    .mini-act {
      padding: 6.5px 9.5px;
      border-radius: 11px;
      border: 1px solid rgba(10, 14, 23, 0.09);
      background: #f8fafc;
      color: var(--ink-primary);
      text-decoration: none;
      font-family: inherit;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      transition:
        transform 0.3s var(--spring-bounce),
        background 0.22s ease,
        color 0.22s ease,
        border-color 0.22s ease;
    }

    .mini-act:hover {
      background: var(--accent-dark);
      color: #ffffff;
      border-color: var(--accent-dark);
      transform: translate3d(0, -1.5px, 0);
    }

    .mini-act:active {
      transform: scale(0.92);
    }

    .mini-act.copied-ok {
      background: #10b981 !important;
      color: #ffffff !important;
      border-color: #10b981 !important;
    }

    .info-footer-actions {
      display: flex;
      gap: 8px;
      opacity: 0;
      transform: translate3d(0, 12px, 0);
    }

    .modal-backdrop.open .info-footer-actions {
      animation: staggerPop 0.5s var(--spring-bounce) 0.34s forwards;
    }

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      margin-bottom: 14px;
    }

    .modal-pic-wrap {
      width: 40px;
      height: 40px;
      border-radius: 14px;
      border: 1.5px solid #ffffff;
      box-shadow: 0 4px 12px rgba(10, 14, 23, 0.12);
    }

    .modal-pic {
      width: 100%;
      height: 100%;
      border-radius: 12px;
      object-fit: cover;
      display: block;
    }

    .modal-handle {
      font-size: 16px;
      font-weight: 800;
      letter-spacing: -0.02em;
    }

    .qr-box {
      margin: 0 auto 12px;
      width: 206px;
      height: 206px;
      padding: 13px;
      border-radius: 22px;
      background: #ffffff;
      border: 1px solid rgba(10, 14, 23, 0.08);
      box-shadow: 0 10px 24px -10px rgba(10, 14, 23, 0.1);
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .qr-box svg {
      width: 100%;
      height: 100%;
      display: block;
    }

    .modal-note {
      font-size: 12px;
      line-height: 1.45;
      color: var(--ink-secondary);
      margin-bottom: 14px;
    }

    .modal-btns {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .m-btn {
      flex: 1;
      min-width: 96px;
      padding: 11px 12px;
      border-radius: 15px;
      font-family: inherit;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      border: none;
      transition: transform 0.35s var(--spring-pop), background 0.22s ease;
    }

    .m-btn:hover {
      transform: translate3d(0, -1.5px, 0);
    }

    .m-btn:active {
      transform: scale(0.95);
    }

    .m-primary {
      background: var(--accent-dark);
      color: #ffffff;
    }

    .m-secondary {
      background: rgba(10, 14, 23, 0.07);
      color: var(--ink-primary);
    }

    .toast {
      position: fixed;
      bottom: 24px;
      left: 50%;
      transform: translate3d(-50%, 70px, 0);
      padding: 10.5px 18px;
      border-radius: 999px;
      background: rgba(10, 14, 23, 0.95);
      color: #ffffff;
      font-size: 12.5px;
      font-weight: 600;
      box-shadow: 0 14px 32px rgba(10, 14, 23, 0.24);
      opacity: 0;
      pointer-events: none;
      transition: transform 0.45s var(--spring-pop), opacity 0.28s ease;
      z-index: 95;
    }

    .toast.visible {
      opacity: 1;
      transform: translate3d(-50%, 0, 0);
    }

    .foot {
      margin-top: 30px;
      text-align: center;
      font-size: 12px;
      color: var(--ink-muted);
    }

    @keyframes cardRise {
      to {
        opacity: 1;
        transform: translate3d(0, 0, 0) scale(1);
      }
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
      }
    }
  </style>
</head>
<body>
  <div class="mesh-bg"></div>
  <div class="grid-overlay"></div>
  <div class="cloud cloud-1"></div>
  <div class="cloud cloud-2"></div>
  <div class="cloud cloud-3"></div>

  <main class="container">
    <section class="hero">
      <span class="corner-mark corner-tl"></span>
      <span class="corner-mark corner-tr"></span>
      <span class="corner-mark corner-bl"></span>
      <span class="corner-mark corner-br"></span>

      <div class="top-pill">
        <span class="live-ring"></span>
        <span>Constructions Boys</span>
      </div>

      <div class="hero-avatar-ring">
        <div class="hero-avatar-inner skeleton-frame">
          <img
            class="hero-avatar-img smooth-avatar"
            src="/static/avatars/ziro.jpg"
            data-fallback="https://ui-avatars.com/api/?name=CB&background=0a0e17&color=ffffff&bold=true"
            alt="Constructions Boys"
          />
        </div>
      </div>

      <div class="hub-heading-row">
        <h1 class="hub-title">Constructions Boys</h1>
        <svg class="verified-check" viewBox="0 0 24 24" fill="currentColor" aria-label="Verified">
          <path d="M12 2L14.8 4.2L18.3 3.9L19.6 7.2L22.5 9.2L21.5 12.6L22.5 16L19.6 18L18.3 21.3L14.8 21L12 23.2L9.2 21L5.7 21.3L4.4 18L1.5 16L2.5 12.6L1.5 9.2L4.4 7.2L5.7 3.9L9.2 4.2L12 2ZM10.4 16.2L17.1 9.5L15.7 8.1L10.4 13.4L8.3 11.3L6.9 12.7L10.4 16.2Z"/>
        </svg>
      </div>

      <div class="sub-handle">Lead: @ziroslftk • Heavy Crew</div>

      <p class="bio">
        Direct IG DM./social info Create ZJ.
      </p>

      <div class="hero-btns">
        <button class="btn-dark" type="button" onclick="openZiroInfo()">
          Info
        </button>
        <a class="btn-light" href="https://ig.me/m/ziroslftk" target="_blank" rel="noopener noreferrer">
          IG DM
        </a>
        <button class="btn-light" type="button" onclick="openIgAction({ handle: '@ziroslftk', username: 'ziroslftk', avatar: '/static/avatars/ziro.jpg', fallback: 'https://ui-avatars.com/api/?name=ZL&background=0a0e17&color=ffffff&bold=true', url: 'https://www.instagram.com/ziroslftk?gwpx=Y3hmMzA0aTdrcHFy' })">
          Call
        </button>
        <a class="btn-light" href="https://www.instagram.com/ziroslftk?gwpx=Y3hmMzA0aTdrcHFy" target="_blank" rel="noopener noreferrer">
          IG
        </a>
      </div>
    </section>

    <section class="controls">
      <div class="controls-top">
        <span class="section-label">Constructions Boys Lineup</span>
        <div class="pill-group">
          <span class="online-pill" id="onlinePill">3 Online</span>
          <span class="count-pill" id="countPill">4 Accounts</span>
        </div>
      </div>

      <div class="filter-row">
        <button class="filter-btn active" data-status="all" type="button">All</button>
        <button class="filter-btn" data-status="online" type="button">
          <span class="dot-sm" style="background:#10b981;"></span>
          Online
        </button>
        <button class="filter-btn" data-status="offline" type="button">
          <span class="dot-sm" style="background:#94a3b8;"></span>
          Offline
        </button>
      </div>

      <div class="role-strip" id="roleStrip">
        <button class="role-chip active" data-role="all" type="button">All Roles</button>
        <button class="role-chip" data-role="Foreman" type="button">Foreman</button>
        <button class="role-chip" data-role="Heavy Crew" type="button">Heavy Crew</button>
        <button class="role-chip" data-role="Ironworks" type="button">Ironworks</button>
        <button class="role-chip" data-role="Site Ops" type="button">Site Ops</button>
      </div>

      <div class="search-wrap">
        <svg class="search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="11" cy="11" r="8"></circle>
          <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
        </svg>
        <input id="searchInput" class="search-input" type="text" placeholder="Search @handle, role, or shift..." autocomplete="off" />
      </div>
    </section>

    <section class="cards" id="cardsList"></section>
    <div class="empty" id="emptyState">No matching accounts found.</div>

    <footer class="foot">Constructions Boys • @ziroslftk</footer>
  </main>

  <!-- Ziro Platforms & Games Modal (Upgraded) -->
  <div class="modal-backdrop" id="ziroInfoModal" role="dialog" aria-modal="true">
    <div class="modal-card info-modal-card">
      <div class="info-banner-glow"></div>

      <div class="info-top-bar">
        <span class="info-tag-pill">
          <span class="live-ring"></span>
          <span>Social &amp; Gaming Hub</span>
        </span>
        <button class="modal-close-x" type="button" aria-label="Close modal" onclick="closeZiroInfo()">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>

      <div class="info-profile-hero">
        <div class="info-avatar-halo">
          <div class="info-avatar-inner skeleton-frame">
            <img
              class="info-avatar-img smooth-avatar"
              src="/static/avatars/ziro.jpg"
              data-fallback="https://ui-avatars.com/api/?name=ZL&background=0a0e17&color=ffffff&bold=true"
              alt="@ziroslftk"
            />
          </div>
        </div>
        <div class="info-name-row">
          <div class="info-title">@ziroslftk</div>
          <svg class="verified-check" style="width:17px;height:17px;" viewBox="0 0 24 24" fill="currentColor" aria-label="Verified">
            <path d="M12 2L14.8 4.2L18.3 3.9L19.6 7.2L22.5 9.2L21.5 12.6L22.5 16L19.6 18L18.3 21.3L14.8 21L12 23.2L9.2 21L5.7 21.3L4.4 18L1.5 16L2.5 12.6L1.5 9.2L4.4 7.2L5.7 3.9L9.2 4.2L12 2ZM10.4 16.2L17.1 9.5L15.7 8.1L10.4 13.4L8.3 11.3L6.9 12.7L10.4 16.2Z"/>
          </svg>
        </div>
        <div class="info-subtitle">Foreman • Tap any button to copy ID or open</div>
      </div>

      <div class="platform-list">
        <!-- Mobile Legends -->
        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:linear-gradient(135deg,#2563eb,#1d4ed8);">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <polygon points="12 2 20 7 20 17 12 22 4 17 4 7"></polygon>
                <path d="M9 12l2 2 4-4"></path>
              </svg>
            </span>
            <div class="plat-meta">
              <div class="plat-name">Mobile Legends</div>
              <div class="plat-val">xing du</div>
              <div class="plat-sub">ID: 974471349</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('xing du', 'Copied ML username: xing du', this)">User</button>
            <button class="mini-act" type="button" onclick="copyText('974471349', 'Copied ML ID: 974471349', this)">ID</button>
          </div>
        </div>

        <!-- TikTok -->
        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:linear-gradient(135deg,#0a0e17,#1e293b);">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor">
                <path d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 0 1-5.2 1.74 2.89 2.89 0 0 1 2.31-4.64 2.93 2.93 0 0 1 .88.13V9.4a6.84 6.84 0 0 0-1-.05A6.33 6.33 0 0 0 5 20.1a6.34 6.34 0 0 0 10.86-4.43v-7a8.16 8.16 0 0 0 4.77 1.52v-3.4a4.85 4.85 0 0 1-1-.1z"/>
              </svg>
            </span>
            <div class="plat-meta">
              <div class="plat-name">TikTok</div>
              <div class="plat-val">@casstheycntrn</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('@casstheycntrn', 'Copied TikTok: @casstheycntrn', this)">Copy</button>
            <a class="mini-act" href="https://www.tiktok.com/@casstheycntrn" target="_blank" rel="noopener noreferrer">Open</a>
          </div>
        </div>

        <!-- Discord -->
        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:linear-gradient(135deg,#5865f2,#4752c4);">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
                <path d="M20.317 4.37a19.791 19.791 0 0 0-4.885-1.515.074.074 0 0 0-.079.037c-.21.375-.444.864-.608 1.25a18.27 18.27 0 0 0-5.487 0 12.64 12.64 0 0 0-.617-1.25.077.077 0 0 0-.079-.037A19.736 19.736 0 0 0 3.677 4.37a.07.07 0 0 0-.032.027C.533 9.046-.32 13.58.099 18.057a.082.082 0 0 0 .031.057 19.9 19.9 0 0 0 5.993 3.03.078.078 0 0 0 .084-.028c.462-.63.874-1.295 1.226-1.994.021-.041.001-.09-.041-.106a13.107 13.107 0 0 1-1.872-.892.077.077 0 0 1-.008-.128 10.2 10.2 0 0 0 .372-.292.074.074 0 0 1 .077-.01c3.928 1.793 8.18 1.793 12.062 0a.074.074 0 0 1 .078.01c.12.098.246.198.373.292a.077.077 0 0 1-.006.127 12.299 12.299 0 0 1-1.873.892.077.077 0 0 0-.041.107c.36.698.772 1.362 1.225 1.993a.076.076 0 0 0 .084.028 19.839 19.839 0 0 0 6.002-3.03.077.077 0 0 0 .032-.054c.5-5.177-.838-9.674-3.549-13.66a.061.061 0 0 0-.031-.028z"/>
              </svg>
            </span>
            <div class="plat-meta">
              <div class="plat-name">Discord</div>
              <div class="plat-val">ziroslf</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('ziroslf', 'Copied Discord: ziroslf', this)">Copy</button>
          </div>
        </div>

        <!-- Roblox -->
        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:linear-gradient(135deg,#111827,#374151);">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linejoin="round">
                <rect x="4" y="4" width="16" height="16" rx="2" transform="rotate(12 12 12)"></rect>
                <rect x="10" y="10" width="4" height="4" transform="rotate(12 12 12)" fill="currentColor"></rect>
              </svg>
            </span>
            <div class="plat-meta">
              <div class="plat-name">Roblox</div>
              <div class="plat-val">yataki20</div>
              <div class="plat-sub">Username: hanz</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('yataki20', 'Copied Roblox: yataki20', this)">Name</button>
            <button class="mini-act" type="button" onclick="copyText('hanz', 'Copied Roblox username: hanz', this)">User</button>
          </div>
        </div>
      </div>

      <div class="info-footer-actions">
        <button class="m-btn m-primary" type="button" onclick="copyAllZiroInfo(this)">Copy All Info</button>
        <button class="m-btn m-secondary" type="button" onclick="closeZiroInfo()">Done</button>
      </div>
    </div>
  </div>

  <!-- IG Call / DM Action Modal -->
  <div class="modal-backdrop" id="igActionModal" role="dialog" aria-modal="true">
    <div class="modal-card">
      <div class="modal-head">
        <div class="modal-pic-wrap skeleton-frame">
          <img class="modal-pic smooth-avatar" id="actionPic" src="" alt="" />
        </div>
        <div class="modal-handle" id="actionHandle">@handle</div>
      </div>
      <p class="modal-note">
        Open IG DM to message or start a call inside Instagram, or open their profile directly.
      </p>
      <div class="modal-btns">
        <a class="m-btn m-primary" id="actionDmLink" href="#" target="_blank" rel="noopener noreferrer">IG DM</a>
        <a class="m-btn m-secondary" id="actionProfileLink" href="#" target="_blank" rel="noopener noreferrer">Open IG</a>
      </div>
      <div style="margin-top:8px;">
        <button class="m-btn m-secondary" style="width:100%;" type="button" onclick="closeIgAction()">Close</button>
      </div>
    </div>
  </div>

  <!-- QR Modal -->
  <div class="modal-backdrop" id="qrModal" role="dialog" aria-modal="true">
    <div class="modal-card">
      <div class="modal-head">
        <div class="modal-pic-wrap skeleton-frame">
          <img class="modal-pic smooth-avatar" id="modalPic" src="" alt="" />
        </div>
        <div class="modal-handle" id="modalHandle">@handle</div>
      </div>
      <div class="qr-box" id="qrBox"></div>
      <p class="modal-note">Scan this QR code to open the Instagram profile.</p>
      <div class="modal-btns">
        <a class="m-btn m-primary" id="modalIgLink" href="#" target="_blank" rel="noopener noreferrer">Open IG</a>
        <button class="m-btn m-secondary" type="button" onclick="closeQr()">Close</button>
      </div>
    </div>
  </div>

  <div class="toast" id="toast">Updated</div>

  <script>
    const shiftStates = [
      "On shift",
      "Active",
      "Standby",
      "Off shift"
    ];

    const nowMs = Date.now();

    const accounts = [
      {
        handle: "@ziroslftk",
        username: "ziroslftk",
        vibe: "Foreman",
        shiftIndex: 0,
        lastUpdated: nowMs,
        status: "online",
        verified: true,
        hasInfoModal: true,
        avatar: "/static/avatars/ziro.jpg",
        fallback: "https://ui-avatars.com/api/?name=ZL&background=0a0e17&color=ffffff&bold=true",
        url: "https://www.instagram.com/ziroslftk?gwpx=Y3hmMzA0aTdrcHFy"
      },
      {
        handle: "@goanjiang",
        username: "goanjiang",
        vibe: "Heavy Crew",
        shiftIndex: 1,
        lastUpdated: nowMs - 60 * 1000,
        status: "online",
        verified: true,
        hasInfoModal: false,
        avatar: "/static/avatars/goanjiang.jpg",
        fallback: "https://ui-avatars.com/api/?name=GJ&background=ee2a7b&color=ffffff&bold=true",
        url: "https://www.instagram.com/goanjiang?knvt=OXNpcWRsM3BzenVp"
      },
      {
        handle: "@k_shinjieee",
        username: "k_shinjieee",
        vibe: "Ironworks",
        shiftIndex: 2,
        lastUpdated: nowMs - 3 * 60 * 1000,
        status: "online",
        verified: true,
        hasInfoModal: false,
        avatar: "/static/avatars/kenshin.jpg",
        fallback: "https://ui-avatars.com/api/?name=KS&background=1e293b&color=ffffff&bold=true",
        url: "https://www.instagram.com/k_shinjieee?jplx=MTdic2loZWRiOWF6Ng=="
      },
      {
        handle: "@geo_aeo",
        username: "geo_aeo",
        vibe: "Site Ops",
        shiftIndex: 3,
        lastUpdated: nowMs - 15 * 60 * 1000,
        status: "offline",
        verified: true,
        hasInfoModal: false,
        avatar: "/static/avatars/geo.jpg",
        fallback: "https://ui-avatars.com/api/?name=GA&background=0ea5e9&color=ffffff&bold=true",
        url: "https://www.instagram.com/geo_aeo?jplx=MTZiMzIwZTdoY2F4ZA=="
      }
    ];

    let activeStatusFilter = "all";
    let activeRoleFilter = "all";
    let fadeTimer = null;

    const cardsList = document.getElementById("cardsList");
    const countPill = document.getElementById("countPill");
    const onlinePill = document.getElementById("onlinePill");
    const searchInput = document.getElementById("searchInput");
    const emptyState = document.getElementById("emptyState");
    const toast = document.getElementById("toast");

    const ziroInfoModal = document.getElementById("ziroInfoModal");
    const igActionModal = document.getElementById("igActionModal");
    const actionPic = document.getElementById("actionPic");
    const actionHandle = document.getElementById("actionHandle");
    const actionDmLink = document.getElementById("actionDmLink");
    const actionProfileLink = document.getElementById("actionProfileLink");

    const qrModal = document.getElementById("qrModal");
    const modalPic = document.getElementById("modalPic");
    const modalHandle = document.getElementById("modalHandle");
    const qrBox = document.getElementById("qrBox");
    const modalIgLink = document.getElementById("modalIgLink");

    let toastTimer;

    function attachSmoothImage(imgEl, src, fallbackUrl) {
      const frame = imgEl.closest(".skeleton-frame");
      imgEl.classList.remove("is-ready");
      if (frame) frame.classList.remove("loaded");

      let usedFallback = false;

      const finishReveal = () => {
        requestAnimationFrame(() => {
          imgEl.classList.add("is-ready");
          if (frame) frame.classList.add("loaded");
        });
      };

      imgEl.onload = finishReveal;
      imgEl.onerror = () => {
        if (!usedFallback && fallbackUrl && imgEl.src !== fallbackUrl) {
          usedFallback = true;
          imgEl.src = fallbackUrl;
        } else {
          finishReveal();
        }
      };

      if (src) {
        imgEl.src = src;
      }

      if (imgEl.complete && imgEl.naturalWidth > 0) {
        finishReveal();
      }
    }

    document.querySelectorAll("img.smooth-avatar[data-fallback]").forEach((img) => {
      attachSmoothImage(img, img.getAttribute("src"), img.dataset.fallback);
    });

    function showToast(msg) {
      toast.textContent = msg;
      toast.classList.add("visible");
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove("visible"), 1900);
    }

    function copyText(text, msg, btnEl = null) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => showToast(msg)).catch(() => showToast(msg));
      } else {
        showToast(msg);
      }

      if (btnEl) {
        const originalText = btnEl.dataset.orig || btnEl.textContent;
        btnEl.dataset.orig = originalText;
        btnEl.textContent = "Copied ✓";
        btnEl.classList.add("copied-ok");
        clearTimeout(btnEl._copyTimer);
        btnEl._copyTimer = setTimeout(() => {
          btnEl.textContent = originalText;
          btnEl.classList.remove("copied-ok");
        }, 1400);
      }
    }

    function copyAllZiroInfo(btnEl) {
      const summary = [
        "IG: @ziroslftk",
        "ML: xing du (ID: 974471349)",
        "TikTok: @casstheycntrn",
        "Discord: ziroslf",
        "Roblox: yataki20 (User: hanz)"
      ].join(" | ");
      copyText(summary, "Copied all @ziroslftk info", btnEl);
    }

    document.querySelectorAll(".plat-item").forEach((item) => {
      item.addEventListener("pointermove", (e) => {
        const rect = item.getBoundingClientRect();
        item.style.setProperty("--px", `${e.clientX - rect.left}px`);
        item.style.setProperty("--py", `${e.clientY - rect.top}px`);
      });
    });

    function formatRelativeStamp(timestampMs) {
      const diffSec = Math.max(0, Math.floor((Date.now() - timestampMs) / 1000));
      if (diffSec < 45) return "Just now";
      const diffMin = Math.floor(diffSec / 60);
      if (diffMin < 60) return `Updated ${diffMin}m ago`;
      const diffHr = Math.floor(diffMin / 60);
      if (diffHr < 24) return `Updated ${diffHr}h ago`;
      const diffDay = Math.floor(diffHr / 24);
      return `Updated ${diffDay}d ago`;
    }

    function getShiftLabel(item) {
      const stateName = shiftStates[item.shiftIndex] || shiftStates[0];
      return `${stateName} • ${formatRelativeStamp(item.lastUpdated)}`;
    }

    function buildQrSvg(text, color = "#0a0e17") {
      const size = 21;
      const matrix = Array.from({ length: size }, () => Array(size).fill(false));

      function drawFinder(r0, c0) {
        for (let r = 0; r < 7; r++) {
          for (let c = 0; c < 7; c++) {
            const border = r === 0 || r === 6 || c === 0 || c === 6;
            const center = r >= 2 && r <= 4 && c >= 2 && c <= 4;
            matrix[r0 + r][c0 + c] = border || center;
          }
        }
      }

      drawFinder(0, 0);
      drawFinder(0, size - 7);
      drawFinder(size - 7, 0);

      for (let i = 8; i < size - 8; i++) {
        matrix[6][i] = i % 2 === 0;
        matrix[i][6] = i % 2 === 0;
      }

      let hash = 2166136261;
      for (let i = 0; i < text.length; i++) {
        hash ^= text.charCodeAt(i);
        hash = Math.imul(hash, 16777619);
      }

      let bitIndex = 0;
      for (let r = 0; r < size; r++) {
        for (let c = 0; c < size; c++) {
          const inTopLeft = r < 8 && c < 8;
          const inTopRight = r < 8 && c >= size - 8;
          const inBottomLeft = r >= size - 8 && c < 8;
          const onTiming = r === 6 || c === 6;
          if (inTopLeft || inTopRight || inBottomLeft || onTiming) continue;

          const mix = hash ^ Math.imul(r + 1, 73856093) ^ Math.imul(c + 1, 19349663) ^ bitIndex;
          matrix[r][c] = ((mix >>> (bitIndex % 16)) & 1) === 1;
          bitIndex++;
        }
      }

      let rects = "";
      for (let r = 0; r < size; r++) {
        for (let c = 0; c < size; c++) {
          if (matrix[r][c]) {
            rects += `<rect x="${c}" y="${r}" width="1" height="1" rx="0.22" fill="${color}"/>`;
          }
        }
      }
      return `<svg viewBox="0 0 ${size} ${size}" shape-rendering="geometricPrecision">${rects}</svg>`;
    }

    function openZiroInfo() {
      ziroInfoModal.classList.add("open");
    }

    function closeZiroInfo() {
      ziroInfoModal.classList.remove("open");
    }

    function openIgAction(item) {
      attachSmoothImage(actionPic, item.avatar, item.fallback);
      actionHandle.textContent = item.handle;
      actionDmLink.href = `https://ig.me/m/${item.username}`;
      actionProfileLink.href = item.url;
      igActionModal.classList.add("open");
    }

    function closeIgAction() {
      igActionModal.classList.remove("open");
    }

    function openQr(item) {
      attachSmoothImage(modalPic, item.avatar, item.fallback);
      modalHandle.textContent = item.handle;
      qrBox.innerHTML = buildQrSvg(item.url);
      modalIgLink.href = item.url;
      qrModal.classList.add("open");
    }

    function closeQr() {
      qrModal.classList.remove("open");
    }

    ziroInfoModal.addEventListener("click", (e) => {
      if (e.target === ziroInfoModal) closeZiroInfo();
    });

    igActionModal.addEventListener("click", (e) => {
      if (e.target === igActionModal) closeIgAction();
    });

    qrModal.addEventListener("click", (e) => {
      if (e.target === qrModal) closeQr();
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        closeZiroInfo();
        closeIgAction();
        closeQr();
      }
    });

    function toggleStatus(idx) {
      accounts[idx].status = accounts[idx].status === "online" ? "offline" : "online";
      accounts[idx].lastUpdated = Date.now();
      showToast(`${accounts[idx].handle} • ${accounts[idx].status} • Just now`);
      renderNow(false);
    }

    function cycleShift(idx) {
      accounts[idx].shiftIndex = (accounts[idx].shiftIndex + 1) % shiftStates.length;
      accounts[idx].lastUpdated = Date.now();
      const stateName = shiftStates[accounts[idx].shiftIndex];
      showToast(`${accounts[idx].handle} • ${stateName} • Just now`);
      renderNow(false);
    }

    function refreshShiftLabelsInPlace() {
      document.querySelectorAll(".shift-chip[data-idx]").forEach((btn) => {
        const idx = Number(btn.dataset.idx);
        if (accounts[idx]) {
          btn.textContent = getShiftLabel(accounts[idx]);
        }
      });
    }

    function updateCounters(filtered) {
      const onlineCount = accounts.filter((a) => a.status === "online").length;
      onlinePill.textContent = `${onlineCount} Online`;
      countPill.textContent = `${filtered.length} ${filtered.length === 1 ? "Account" : "Accounts"}`;
    }

    function renderNow(animateEnter = true) {
      const q = searchInput.value.toLowerCase().trim();
      const filtered = accounts
        .map((acc, idx) => ({ ...acc, _idx: idx }))
        .filter((acc) => {
          const shiftText = getShiftLabel(acc);
          const matchStatus = activeStatusFilter === "all" || acc.status === activeStatusFilter;
          const matchRole = activeRoleFilter === "all" || acc.vibe === activeRoleFilter;
          const matchText =
            !q ||
            acc.handle.toLowerCase().includes(q) ||
            acc.vibe.toLowerCase().includes(q) ||
            acc.status.toLowerCase().includes(q) ||
            shiftText.toLowerCase().includes(q);
          return matchStatus && matchRole && matchText;
        });

      cardsList.innerHTML = "";
      updateCounters(filtered);

      if (!filtered.length) {
        emptyState.style.display = "block";
        requestAnimationFrame(() => emptyState.classList.add("visible"));
      } else {
        emptyState.classList.remove("visible");
        emptyState.style.display = "none";
      }

      const checkSvg = `
        <svg class="mini-check" viewBox="0 0 24 24" fill="currentColor" aria-label="Verified">
          <path d="M12 2L14.8 4.2L18.3 3.9L19.6 7.2L22.5 9.2L21.5 12.6L22.5 16L19.6 18L18.3 21.3L14.8 21L12 23.2L9.2 21L5.7 21.3L4.4 18L1.5 16L2.5 12.6L1.5 9.2L4.4 7.2L5.7 3.9L9.2 4.2L12 2ZM10.4 16.2L17.1 9.5L15.7 8.1L10.4 13.4L8.3 11.3L6.9 12.7L10.4 16.2Z"/>
        </svg>
      `;

      filtered.forEach((item, i) => {
        const isOnline = item.status === "online";
        const shiftLabel = getShiftLabel(item);
        const card = document.createElement("div");
        card.className = "card";
        if (animateEnter) {
          card.style.animation = `cardRise 0.65s var(--spring-pop) ${0.05 + i * 0.05}s forwards`;
        } else {
          card.style.opacity = "1";
          card.style.transform = "translate3d(0, 0, 0) scale(1)";
        }

        const infoBtnHtml = item.hasInfoModal
          ? `<button class="action-pill info-btn" type="button" aria-label="Info ${item.handle}">Info</button>`
          : "";

        card.innerHTML = `
          <a class="card-main" href="${item.url}" target="_blank" rel="noopener noreferrer">
            <div class="avatar-box">
              <div class="avatar-ring ${isOnline ? "" : "offline-ring"}">
                <div class="avatar-inner skeleton-frame">
                  <img
                    class="avatar-img smooth-avatar"
                    alt="${item.handle}"
                  />
                </div>
              </div>
              <span class="status-badge ${isOnline ? "" : "offline"}"></span>
            </div>
            <div class="info">
              <div class="handle-line">
                <span class="handle-txt">${item.handle}</span>
                ${item.verified ? checkSvg : ""}
              </div>
              <div class="meta-line">
                <button
                  class="status-chip ${isOnline ? "online" : "offline"}"
                  type="button"
                  title="Toggle Online/Offline"
                >
                  <span class="dot-sm" style="background:${isOnline ? "#10b981" : "#94a3b8"};"></span>
                  ${isOnline ? "Online" : "Offline"}
                </button>
                <span class="vibe-tag">${item.vibe}</span>
                <button
                  class="shift-chip"
                  data-idx="${item._idx}"
                  type="button"
                  title="Cycle shift note"
                >${shiftLabel}</button>
              </div>
            </div>
          </a>
          <div class="card-actions">
            ${infoBtnHtml}
            <a class="action-pill" href="https://ig.me/m/${item.username}" target="_blank" rel="noopener noreferrer">DM</a>
            <button class="action-pill call-btn" type="button" aria-label="Call ${item.handle}">Call</button>
            <button class="action-pill qr-btn" type="button" aria-label="QR ${item.handle}">QR</button>
            <a class="follow-pill" href="${item.url}" target="_blank" rel="noopener noreferrer">
              <span>IG</span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                <line x1="7" y1="17" x2="17" y2="7"></line>
                <polyline points="7 7 17 7 17 17"></polyline>
              </svg>
            </a>
          </div>
        `;

        const avatarImgEl = card.querySelector(".avatar-img");
        attachSmoothImage(avatarImgEl, item.avatar, item.fallback);

        const infoBtnEl = card.querySelector(".info-btn");
        if (infoBtnEl) {
          infoBtnEl.addEventListener("click", (e) => {
            e.stopPropagation();
            openZiroInfo();
          });
        }

        card.querySelector(".status-chip").addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          toggleStatus(item._idx);
        });

        card.querySelector(".shift-chip").addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          cycleShift(item._idx);
        });

        card.querySelector(".call-btn").addEventListener("click", (e) => {
          e.stopPropagation();
          openIgAction(item);
        });

        card.querySelector(".qr-btn").addEventListener("click", (e) => {
          e.stopPropagation();
          openQr(item);
        });

        card.addEventListener("pointermove", (e) => {
          const rect = card.getBoundingClientRect();
          card.style.setProperty("--mx", `${e.clientX - rect.left}px`);
          card.style.setProperty("--my", `${e.clientY - rect.top}px`);
        });

        cardsList.appendChild(card);
      });

      cardsList.classList.remove("fading-out");
    }

    function smoothFilterRender() {
      clearTimeout(fadeTimer);
      cardsList.classList.add("fading-out");
      cardsList.querySelectorAll(".card").forEach((el) => el.classList.add("card-exit"));
      fadeTimer = setTimeout(() => {
        renderNow(true);
      }, 170);
    }

    document.querySelectorAll(".filter-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (activeStatusFilter === btn.dataset.status) return;
        activeStatusFilter = btn.dataset.status;
        document.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        smoothFilterRender();
      });
    });

    document.querySelectorAll(".role-chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        if (activeRoleFilter === chip.dataset.role) return;
        activeRoleFilter = chip.dataset.role;
        document.querySelectorAll(".role-chip").forEach((c) => c.classList.remove("active"));
        chip.classList.add("active");
        smoothFilterRender();
      });
    });

    searchInput.addEventListener("input", smoothFilterRender);

    renderNow(true);
    setInterval(refreshShiftLabelsInPlace, 15000);
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
