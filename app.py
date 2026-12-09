import json
import os
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

NOTE_FILE = "note_data.json"
DEFAULT_NOTE = "4am grind • tara rank"
NOTE_PIN = "ziro4am"  # Palitan mo ito ng sarili mong secret PIN


def read_shared_note() -> str:
    if os.path.exists(NOTE_FILE):
        try:
            with open(NOTE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                note = str(data.get("note", "")).strip()
                if note:
                    return note[:65]
        except Exception:
            pass
    return DEFAULT_NOTE


def write_shared_note(new_note: str) -> str:
    cleaned = new_note.strip()[:65] or DEFAULT_NOTE
    with open(NOTE_FILE, "w", encoding="utf-8") as f:
        json.dump({"note": cleaned}, f, ensure_ascii=False)
    return cleaned


@app.route("/note", methods=["GET", "POST"])
def shared_note():
    if request.method == "GET":
        return jsonify({"note": read_shared_note()})

    payload = request.get_json(silent=True) or {}
    pin = str(payload.get("pin", "")).strip()
    if pin != NOTE_PIN:
        return jsonify({"ok": False, "error": "Wrong PIN"}), 403

    saved = write_shared_note(str(payload.get("note", "")))
    return jsonify({"ok": True, "note": saved})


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
      --bg-base: #0a0e17;
      --glass-1: rgba(255, 255, 255, 0.78);
      --glass-2: rgba(255, 255, 255, 0.96);
      --border-bright: rgba(255, 255, 255, 0.95);
      --ink-primary: #0a0e17;
      --ink-secondary: #334155;
      --ink-muted: #64748b;
      --accent-dark: #0a0e17;
      --accent-amber: #f59e0b;
      --accent-sky: #0ea5e9;
      --badge-grad: linear-gradient(135deg, #0a0e17 0%, #1e293b 55%, #f59e0b 100%);
      --ig-grad: linear-gradient(135deg, #f9ce34 0%, #ee2a7b 52%, #6228d7 100%);
      --online-color: #10b981;
      --offline-color: #94a3b8;
      --shadow-card:
        0 18px 40px -16px rgba(0, 0, 0, 0.35),
        0 4px 14px -2px rgba(0, 0, 0, 0.14),
        inset 0 1px 0 0 rgba(255, 255, 255, 0.95);
      --ease-smooth: cubic-bezier(0.22, 1, 0.36, 1);
      --spring-pop: cubic-bezier(0.22, 1.3, 0.36, 1);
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

    .profile-bg-photo {
      position: fixed;
      inset: 0;
      z-index: -3;
      background-image: url("/static/bg/kaneki.jpg");
      background-size: cover;
      background-position: center 22%;
      background-repeat: no-repeat;
      transform: scale(1.03);
      filter: contrast(1.06) saturate(0.88);
    }

    .profile-bg-scrim {
      position: fixed;
      inset: 0;
      z-index: -2;
      pointer-events: none;
      background:
        radial-gradient(circle at 50% 18%, rgba(10, 14, 23, 0.28) 0%, rgba(10, 14, 23, 0.72) 78%),
        linear-gradient(180deg, rgba(10, 14, 23, 0.26) 0%, rgba(10, 14, 23, 0.78) 100%);
    }

    .container {
      width: 100%;
      max-width: 480px;
    }

    .hero {
      position: relative;
      background:
        linear-gradient(180deg, rgba(10, 14, 23, 0.35) 0%, rgba(255, 255, 255, 0.84) 34%, rgba(255, 255, 255, 0.9) 100%),
        url("/static/bg/kaneki.jpg") center 20% / cover no-repeat;
      backdrop-filter: blur(18px) saturate(160%);
      -webkit-backdrop-filter: blur(18px) saturate(160%);
      border: 1.5px solid var(--border-bright);
      border-radius: 32px;
      padding: 24px 20px 22px;
      text-align: center;
      box-shadow: var(--shadow-card);
      overflow: hidden;
      opacity: 0;
      transform: translate3d(0, 22px, 0) scale(0.97);
      animation: cardRise 0.8s var(--spring-pop) forwards;
    }

    .hero-inner {
      position: relative;
      z-index: 2;
      background: rgba(255, 255, 255, 0.78);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(255, 255, 255, 0.9);
      border-radius: 26px;
      padding: 18px 16px 18px;
    }

    .top-pill {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 5px 13px;
      border-radius: 999px;
      background: var(--accent-dark);
      color: #ffffff;
      font-size: 10.5px;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 12px;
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

    .thought-note-wrap {
      display: flex;
      flex-direction: column;
      align-items: center;
      margin-bottom: 8px;
    }

    .thought-bubble-btn {
      position: relative;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      max-width: 290px;
      padding: 8px 14px;
      border-radius: 999px;
      background: #0a0e17;
      color: #ffffff;
      border: 1.5px solid rgba(255, 255, 255, 0.9);
      box-shadow: 0 10px 22px -8px rgba(10, 14, 23, 0.45);
      font-family: inherit;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.35s var(--spring-pop), background 0.2s ease;
    }

    .thought-bubble-btn:hover {
      transform: translate3d(0, -2px, 0) scale(1.02);
      background: #141b2d;
    }

    .thought-bubble-btn:active {
      transform: scale(0.96);
    }

    .thought-emote {
      font-size: 14px;
      line-height: 1;
      flex-shrink: 0;
    }

    .thought-text {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .thought-puffs {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 3px;
      margin-top: 3px;
      pointer-events: none;
    }

    .puff-big {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #0a0e17;
      border: 1.5px solid #ffffff;
    }

    .puff-small {
      width: 5px;
      height: 5px;
      border-radius: 50%;
      background: #0a0e17;
      border: 1px solid #ffffff;
    }

    .hero-avatar-ring {
      position: relative;
      width: 92px;
      height: 92px;
      margin: 2px auto 12px;
      border-radius: 50%;
      padding: 3.5px;
      background: var(--badge-grad);
      box-shadow: 0 14px 28px -10px rgba(10, 14, 23, 0.35);
      transition: transform 0.6s var(--spring-pop);
    }

    .hero:hover .hero-avatar-ring {
      transform: scale(1.05) rotate(3deg);
    }

    .hero-avatar-img {
      width: 100%;
      height: 100%;
      border-radius: 50%;
      object-fit: cover;
      border: 3px solid #ffffff;
      background: #0a0e17;
      display: block;
    }

    .hub-heading-row {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
    }

    .hub-title {
      font-size: 21px;
      font-weight: 800;
      letter-spacing: -0.03em;
      color: var(--ink-primary);
    }

    .verified-check {
      width: 19px;
      height: 19px;
      color: var(--accent-sky);
      flex-shrink: 0;
    }

    .sub-handle {
      margin-top: 3px;
      font-size: 12px;
      font-weight: 700;
      color: var(--ink-secondary);
    }

    .bio {
      margin: 7px auto 0;
      max-width: 320px;
      font-size: 12px;
      line-height: 1.45;
      color: var(--ink-secondary);
      font-weight: 600;
    }

    .wave-bar-card {
      margin-top: 14px;
      padding: 10px 14px;
      border-radius: 18px;
      background: #0a0e17;
      color: #ffffff;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: 0 12px 24px -10px rgba(10, 14, 23, 0.55);
      cursor: pointer;
      border: 1px solid rgba(255, 255, 255, 0.16);
      transition: transform 0.3s var(--spring-pop);
    }

    .wave-bar-card:active {
      transform: scale(0.985);
    }

    .wave-track-meta {
      display: flex;
      align-items: center;
      gap: 8px;
      min-width: 0;
    }

    .wave-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #ffffff;
      flex-shrink: 0;
      opacity: 0.9;
    }

    .wave-title {
      font-size: 12.5px;
      font-weight: 800;
      letter-spacing: 0.01em;
      color: #ffffff;
      white-space: nowrap;
    }

    .wave-sub {
      font-size: 10.5px;
      font-weight: 600;
      color: rgba(255, 255, 255, 0.68);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .smooth-wave {
      display: inline-flex;
      align-items: center;
      gap: 3px;
      height: 20px;
      flex-shrink: 0;
    }

    .smooth-bar {
      width: 3px;
      height: 5px;
      border-radius: 999px;
      background: #ffffff;
      transform-origin: center;
      transition: height 0.25s var(--ease-smooth), opacity 0.25s ease;
    }

    .smooth-wave.active .smooth-bar {
      animation: ultraSmoothWave 1.15s cubic-bezier(0.37, 0, 0.63, 1) infinite alternate;
    }

    .smooth-wave.paused .smooth-bar {
      height: 4px;
      opacity: 0.45;
      animation: none;
    }

    .smooth-bar:nth-child(1) { animation-delay: -0.0s; }
    .smooth-bar:nth-child(2) { animation-delay: -0.14s; }
    .smooth-bar:nth-child(3) { animation-delay: -0.28s; }
    .smooth-bar:nth-child(4) { animation-delay: -0.42s; }
    .smooth-bar:nth-child(5) { animation-delay: -0.56s; }
    .smooth-bar:nth-child(6) { animation-delay: -0.42s; }
    .smooth-bar:nth-child(7) { animation-delay: -0.28s; }
    .smooth-bar:nth-child(8) { animation-delay: -0.14s; }

    @keyframes ultraSmoothWave {
      0% { height: 4px; }
      50% { height: 14px; }
      100% { height: 20px; }
    }

    .hero-btns {
      display: flex;
      flex-wrap: nowrap;
      justify-content: center;
      gap: 7px;
      margin-top: 12px;
    }

    .btn-dark {
      flex: 1;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 10px 10px;
      border-radius: 14px;
      background: var(--accent-dark);
      color: #ffffff;
      text-decoration: none;
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 700;
      border: none;
      cursor: pointer;
      white-space: nowrap;
      transition: transform 0.35s var(--spring-pop), background 0.2s ease;
    }

    .btn-dark:hover {
      background: #141b2d;
      transform: translate3d(0, -1.5px, 0);
    }

    .btn-light {
      flex: 1;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 10px 8px;
      border-radius: 14px;
      background: rgba(255, 255, 255, 0.94);
      border: 1px solid rgba(10, 14, 23, 0.08);
      color: var(--ink-primary);
      text-decoration: none;
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: transform 0.35s var(--spring-pop), background 0.2s ease;
    }

    .btn-light:hover {
      background: #ffffff;
      transform: translate3d(0, -1.5px, 0);
    }

    .controls {
      margin: 16px 0 12px;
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
      color: #ffffff;
      text-shadow: 0 2px 8px rgba(0, 0, 0, 0.45);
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
      background: rgba(255, 255, 255, 0.9);
      color: var(--ink-primary);
    }

    .online-pill {
      font-size: 11px;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 999px;
      background: rgba(16, 185, 129, 0.22);
      border: 1px solid rgba(16, 185, 129, 0.45);
      color: #a7f3d0;
    }

    .filter-row {
      display: flex;
      gap: 6px;
    }

    .filter-btn {
      flex: 1;
      padding: 8px 8px;
      border-radius: 13px;
      border: 1px solid rgba(255, 255, 255, 0.65);
      background: rgba(255, 255, 255, 0.8);
      backdrop-filter: blur(14px);
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 700;
      color: var(--ink-secondary);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      transition: transform 0.35s var(--spring-pop), background 0.22s ease, color 0.22s ease;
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
      border: 1px solid rgba(255, 255, 255, 0.65);
      background: rgba(255, 255, 255, 0.8);
      font-family: inherit;
      font-size: 11px;
      font-weight: 700;
      color: var(--ink-secondary);
      cursor: pointer;
      white-space: nowrap;
      transition: transform 0.35s var(--spring-pop), background 0.22s ease, color 0.22s ease;
    }

    .role-chip.active {
      background: #f59e0b;
      border-color: #f59e0b;
      color: #0a0e17;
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
      padding: 11px 15px 11px 39px;
      border-radius: 18px;
      border: 1.5px solid var(--border-bright);
      background: rgba(255, 255, 255, 0.86);
      backdrop-filter: blur(20px);
      font-family: inherit;
      font-size: 13px;
      font-weight: 500;
      color: var(--ink-primary);
      outline: none;
      box-shadow: var(--shadow-card);
    }

    .cards {
      display: flex;
      flex-direction: column;
      gap: 10px;
      opacity: 1;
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
      border-radius: 22px;
      background: rgba(255, 255, 255, 0.84);
      backdrop-filter: blur(24px) saturate(175%);
      -webkit-backdrop-filter: blur(24px) saturate(175%);
      border: 1.5px solid var(--border-bright);
      box-shadow: var(--shadow-card);
      overflow: hidden;
      opacity: 0;
      transform: translate3d(0, 18px, 0) scale(0.98);
      transition: transform 0.45s var(--spring-pop), background 0.25s ease;
    }

    .card.card-exit {
      opacity: 0 !important;
      transform: translate3d(0, -8px, 0) scale(0.97) !important;
    }

    .card:hover {
      background: rgba(255, 255, 255, 0.95);
      transform: translate3d(0, -2px, 0);
    }

    .card-main {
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
      width: 46px;
      height: 46px;
      flex-shrink: 0;
    }

    .avatar-ring {
      width: 100%;
      height: 100%;
      border-radius: 16px;
      padding: 2px;
      background: var(--ig-grad);
    }

    .avatar-ring.offline-ring {
      background: linear-gradient(135deg, #cbd5e1 0%, #e2e8f0 100%);
    }

    .avatar-img {
      width: 100%;
      height: 100%;
      border-radius: 14px;
      object-fit: cover;
      border: 2px solid #ffffff;
      background: #ffffff;
      display: block;
    }

    .status-badge {
      position: absolute;
      right: -3px;
      bottom: -3px;
      width: 13px;
      height: 13px;
      border-radius: 50%;
      border: 2px solid #ffffff;
      background: var(--online-color);
    }

    .status-badge.offline {
      background: var(--offline-color);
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
    }

    .status-chip.online {
      background: rgba(16, 185, 129, 0.16);
      color: #047857;
    }

    .status-chip.offline {
      background: rgba(148, 163, 184, 0.22);
      color: #475569;
    }

    .vibe-tag {
      font-size: 10.5px;
      font-weight: 700;
      padding: 2.5px 8px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.9);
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
    }

    .card-actions {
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
      border: 1px solid rgba(10, 14, 23, 0.08);
      background: rgba(255, 255, 255, 0.92);
      color: var(--ink-primary);
      text-decoration: none;
      font-family: inherit;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
    }

    .follow-pill {
      display: inline-flex;
      align-items: center;
      gap: 3px;
      padding: 7px 10px;
      border-radius: 11px;
      background: var(--accent-dark);
      color: #ffffff;
      text-decoration: none;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .follow-pill svg {
      width: 11px;
      height: 11px;
    }

    .empty {
      display: none;
      text-align: center;
      padding: 32px 20px;
      border-radius: 24px;
      background: rgba(255, 255, 255, 0.86);
      color: var(--ink-secondary);
      font-size: 13px;
      font-weight: 500;
      opacity: 0;
    }

    .empty.visible {
      opacity: 1;
    }

    .modal-backdrop {
      position: fixed;
      inset: 0;
      z-index: 80;
      background: rgba(10, 14, 23, 0.45);
      backdrop-filter: blur(12px);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 18px;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.25s var(--ease-smooth);
    }

    .modal-backdrop.open {
      opacity: 1;
      pointer-events: auto;
    }

    .modal-card {
      width: 100%;
      max-width: 370px;
      max-height: 88vh;
      overflow-y: auto;
      border-radius: 28px;
      background: rgba(255, 255, 255, 0.98);
      border: 1.5px solid #ffffff;
      box-shadow: 0 30px 65px -15px rgba(10, 14, 23, 0.35);
      padding: 20px 18px;
      text-align: center;
    }

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      margin-bottom: 12px;
    }

    .modal-pic {
      width: 38px;
      height: 38px;
      border-radius: 13px;
      object-fit: cover;
    }

    .modal-handle {
      font-size: 16px;
      font-weight: 800;
    }

    .note-input {
      width: 100%;
      padding: 11px 13px;
      border-radius: 14px;
      border: 1.5px solid rgba(10, 14, 23, 0.14);
      font-family: inherit;
      font-size: 13px;
      font-weight: 600;
      color: var(--ink-primary);
      margin-bottom: 10px;
      outline: none;
    }

    .note-input:focus {
      border-color: var(--accent-dark);
    }

    .qr-box {
      margin: 0 auto 12px;
      width: 200px;
      height: 200px;
      padding: 12px;
      border-radius: 20px;
      background: #ffffff;
      border: 1px solid rgba(10, 14, 23, 0.08);
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .qr-box svg {
      width: 100%;
      height: 100%;
    }

    .modal-note {
      font-size: 12px;
      line-height: 1.45;
      color: var(--ink-secondary);
      margin-bottom: 12px;
    }

    .platform-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
      text-align: left;
      margin-bottom: 14px;
    }

    .plat-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 12px;
      border-radius: 16px;
      background: rgba(241, 245, 249, 0.9);
    }

    .plat-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .plat-logo {
      width: 32px;
      height: 32px;
      border-radius: 10px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      color: #ffffff;
    }

    .plat-meta {
      min-width: 0;
    }

    .plat-name {
      font-size: 10.5px;
      font-weight: 800;
      text-transform: uppercase;
      color: var(--ink-secondary);
    }

    .plat-val {
      font-size: 13px;
      font-weight: 800;
      color: var(--ink-primary);
    }

    .plat-sub {
      font-size: 11px;
      font-weight: 600;
      color: var(--ink-secondary);
    }

    .plat-btns {
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .mini-act {
      padding: 6px 9px;
      border-radius: 10px;
      border: 1px solid rgba(10, 14, 23, 0.1);
      background: #ffffff;
      color: var(--ink-primary);
      text-decoration: none;
      font-family: inherit;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }

    .modal-btns {
      display: flex;
      gap: 8px;
    }

    .m-btn {
      flex: 1;
      padding: 10.5px 12px;
      border-radius: 14px;
      font-family: inherit;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border: none;
    }

    .m-primary {
      background: var(--accent-dark);
      color: #ffffff;
    }

    .m-secondary {
      background: rgba(10, 14, 23, 0.08);
      color: var(--ink-primary);
    }

    .toast {
      position: fixed;
      bottom: 24px;
      left: 50%;
      transform: translate3d(-50%, 70px, 0);
      padding: 10px 18px;
      border-radius: 999px;
      background: #0a0e17;
      color: #ffffff;
      font-size: 12.5px;
      font-weight: 600;
      opacity: 0;
      pointer-events: none;
      transition: transform 0.4s var(--spring-pop), opacity 0.25s ease;
      z-index: 95;
    }

    .toast.visible {
      opacity: 1;
      transform: translate3d(-50%, 0, 0);
    }

    .foot {
      margin-top: 28px;
      text-align: center;
      font-size: 12px;
      color: rgba(255, 255, 255, 0.72);
    }

    @keyframes cardRise {
      to {
        opacity: 1;
        transform: translate3d(0, 0, 0) scale(1);
      }
    }
  </style>
</head>
<body>
  <audio id="bgMusic" src="/static/audio/4am.mp3" autoplay loop preload="auto" style="display:none;"></audio>
  <div class="profile-bg-photo" aria-hidden="true"></div>
  <div class="profile-bg-scrim" aria-hidden="true"></div>

  <main class="container">
    <section class="hero">
      <div class="hero-inner">
        <div class="top-pill">
          <span class="live-ring"></span>
          <span>Constructions Boys</span>
        </div>

        <div class="thought-note-wrap">
          <button
            class="thought-bubble-btn"
            id="thoughtBubbleBtn"
            type="button"
            title="Tap to update note for everyone"
            onclick="openNoteModal()"
          >
            <span class="thought-emote" aria-hidden="true">💭</span>
            <span class="thought-text" id="thoughtBubbleText">{{ current_note }}</span>
          </button>
          <div class="thought-puffs" aria-hidden="true">
            <span class="puff-big"></span>
            <span class="puff-small"></span>
          </div>
        </div>

        <div class="hero-avatar-ring">
          <img
            class="hero-avatar-img"
            src="/static/avatars/ziro.jpg"
            alt="Constructions Boys"
            onerror="this.src='https://ui-avatars.com/api/?name=CB&background=0a0e17&color=ffffff&bold=true'"
          />
        </div>

        <div class="hub-heading-row">
          <h1 class="hub-title">Constructions Boys</h1>
          <svg class="verified-check" viewBox="0 0 24 24" fill="currentColor" aria-label="Verified">
            <path d="M12 2L14.8 4.2L18.3 3.9L19.6 7.2L22.5 9.2L21.5 12.6L22.5 16L19.6 18L18.3 21.3L14.8 21L12 23.2L9.2 21L5.7 21.3L4.4 18L1.5 16L2.5 12.6L1.5 9.2L4.4 7.2L5.7 3.9L9.2 4.2L12 2ZM10.4 16.2L17.1 9.5L15.7 8.1L10.4 13.4L8.3 11.3L6.9 12.7L10.4 16.2Z"/>
          </svg>
        </div>

        <div class="sub-handle">Lead: @ziroslftk • Heavy Crew</div>

        <p class="bio">
          Direct IG DM / social info • Create ZJ
        </p>

        <div class="wave-bar-card" id="waveCard" role="button" tabindex="0" onclick="toggleAudio()">
          <div class="wave-track-meta">
            <span class="wave-dot"></span>
            <span class="wave-title">4 am</span>
            <span class="wave-sub" id="waveStatusLabel">Playing • Tap to pause</span>
          </div>
          <div class="smooth-wave active" id="smoothWave" aria-hidden="true">
            <span class="smooth-bar"></span>
            <span class="smooth-bar"></span>
            <span class="smooth-bar"></span>
            <span class="smooth-bar"></span>
            <span class="smooth-bar"></span>
            <span class="smooth-bar"></span>
            <span class="smooth-bar"></span>
            <span class="smooth-bar"></span>
          </div>
        </div>

        <div class="hero-btns">
          <button class="btn-dark" type="button" onclick="openZiroInfo()">Info</button>
          <a class="btn-light" href="https://ig.me/m/ziroslftk" target="_blank" rel="noopener noreferrer">IG DM</a>
          <button class="btn-light" type="button" onclick="openIgAction({ handle: '@ziroslftk', username: 'ziroslftk', avatar: '/static/avatars/ziro.jpg', fallback: 'https://ui-avatars.com/api/?name=ZL&background=0a0e17&color=ffffff&bold=true', url: 'https://www.instagram.com/ziroslftk?gwpx=Y3hmMzA0aTdrcHFy' })">Call</button>
          <a class="btn-light" href="https://www.instagram.com/ziroslftk?gwpx=Y3hmMzA0aTdrcHFy" target="_blank" rel="noopener noreferrer">IG</a>
        </div>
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

  <!-- Shared Note Editor Modal -->
  <div class="modal-backdrop" id="noteModal" role="dialog" aria-modal="true">
    <div class="modal-card">
      <div class="modal-handle" style="margin-bottom:8px;">💭 Update Public Note</div>
      <p class="modal-note">Lahat ng bisita sa website ay makikita ang note na ito:</p>
      <input id="noteInput" class="note-input" type="text" maxlength="65" placeholder="Hal. 4am rank grind • tara" />
      <input id="pinInput" class="note-input" type="password" placeholder="Enter your PIN (default: ziro4am)" />
      <div class="modal-btns">
        <button class="m-btn m-primary" id="saveNoteBtn" type="button" onclick="saveNote()">Save for All</button>
        <button class="m-btn m-secondary" type="button" onclick="closeNoteModal()">Cancel</button>
      </div>
    </div>
  </div>

  <!-- Ziro Platforms & Games Modal -->
  <div class="modal-backdrop" id="ziroInfoModal" role="dialog" aria-modal="true">
    <div class="modal-card">
      <div class="modal-head">
        <img class="modal-pic" src="/static/avatars/ziro.jpg" alt="@ziroslftk" onerror="this.src='https://ui-avatars.com/api/?name=ZL&background=0a0e17&color=ffffff&bold=true'" />
        <div class="modal-handle">@ziroslftk • Platforms</div>
      </div>

      <div class="platform-list">
        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:linear-gradient(135deg,#2563eb,#1d4ed8);">ML</span>
            <div class="plat-meta">
              <div class="plat-name">Mobile Legends</div>
              <div class="plat-val">xing du</div>
              <div class="plat-sub">ID: 974471349</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('xing du', 'Copied ML username: xing du')">User</button>
            <button class="mini-act" type="button" onclick="copyText('974471349', 'Copied ML ID: 974471349')">ID</button>
          </div>
        </div>

        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:#0a0e17;">TT</span>
            <div class="plat-meta">
              <div class="plat-name">TikTok</div>
              <div class="plat-val">@casstheycntrn</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('@casstheycntrn', 'Copied TikTok: @casstheycntrn')">Copy</button>
            <a class="mini-act" href="https://www.tiktok.com/@casstheycntrn" target="_blank" rel="noopener noreferrer">Open</a>
          </div>
        </div>

        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:#5865f2;">DC</span>
            <div class="plat-meta">
              <div class="plat-name">Discord</div>
              <div class="plat-val">ziroslf</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('ziroslf', 'Copied Discord: ziroslf')">Copy</button>
          </div>
        </div>

        <div class="plat-item">
          <div class="plat-left">
            <span class="plat-logo" style="background:linear-gradient(135deg,#111827,#374151);">RB</span>
            <div class="plat-meta">
              <div class="plat-name">Roblox</div>
              <div class="plat-val">yataki20</div>
              <div class="plat-sub">Username: hanz</div>
            </div>
          </div>
          <div class="plat-btns">
            <button class="mini-act" type="button" onclick="copyText('yataki20', 'Copied Roblox: yataki20')">Name</button>
            <button class="mini-act" type="button" onclick="copyText('hanz', 'Copied Roblox username: hanz')">User</button>
          </div>
        </div>
      </div>

      <button class="m-btn m-secondary" style="width:100%;" type="button" onclick="closeZiroInfo()">Close</button>
    </div>
  </div>

  <!-- IG Call / DM Action Modal -->
  <div class="modal-backdrop" id="igActionModal" role="dialog" aria-modal="true">
    <div class="modal-card">
      <div class="modal-head">
        <img class="modal-pic" id="actionPic" src="" alt="" />
        <div class="modal-handle" id="actionHandle">@handle</div>
      </div>
      <p class="modal-note">Open IG DM to message or call inside Instagram, or view profile.</p>
      <div class="modal-btns">
        <a class="m-btn m-primary" id="actionDmLink" href="#" target="_blank" rel="noopener noreferrer">IG DM</a>
        <a class="m-btn m-secondary" id="actionProfileLink" href="#" target="_blank" rel="noopener noreferrer">IG</a>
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
        <img class="modal-pic" id="modalPic" src="" alt="" />
        <div class="modal-handle" id="modalHandle">@handle</div>
      </div>
      <div class="qr-box" id="qrBox"></div>
      <p class="modal-note">Scan this QR code to open the Instagram profile.</p>
      <div class="modal-btns">
        <a class="m-btn m-primary" id="modalIgLink" href="#" target="_blank" rel="noopener noreferrer">IG</a>
        <button class="m-btn m-secondary" type="button" onclick="closeQr()">Close</button>
      </div>
    </div>
  </div>

  <div class="toast" id="toast">Updated</div>

  <script>
    const PIN_STORAGE_KEY = "cb_owner_pin_v1";
    const thoughtBubbleText = document.getElementById("thoughtBubbleText");
    const noteModal = document.getElementById("noteModal");
    const noteInput = document.getElementById("noteInput");
    const pinInput = document.getElementById("pinInput");
    const saveNoteBtn = document.getElementById("saveNoteBtn");

    function openNoteModal() {
      noteInput.value = thoughtBubbleText.textContent;
      pinInput.value = localStorage.getItem(PIN_STORAGE_KEY) || "";
      noteModal.classList.add("open");
      setTimeout(() => noteInput.focus(), 50);
    }

    function closeNoteModal() {
      noteModal.classList.remove("open");
    }

    async function saveNote() {
      const note = noteInput.value.trim();
      const pin = pinInput.value.trim();
      if (!pin) {
        showToast("Enter your PIN first");
        pinInput.focus();
        return;
      }

      saveNoteBtn.disabled = true;
      saveNoteBtn.textContent = "Saving...";
      try {
        const res = await fetch("/note", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ note, pin })
        });
        const data = await res.json();
        if (!res.ok || !data.ok) {
          showToast(data.error || "Wrong PIN");
          return;
        }
        thoughtBubbleText.textContent = data.note;
        localStorage.setItem(PIN_STORAGE_KEY, pin);
        closeNoteModal();
        showToast("Public note updated for everyone");
      } catch (err) {
        showToast("Network error saving note");
      } finally {
        saveNoteBtn.disabled = false;
        saveNoteBtn.textContent = "Save for All";
      }
    }

    noteModal.addEventListener("click", (e) => {
      if (e.target === noteModal) closeNoteModal();
    });

    const bgMusic = document.getElementById("bgMusic");
    const smoothWave = document.getElementById("smoothWave");
    const waveStatusLabel = document.getElementById("waveStatusLabel");
    let wantsPlay = true;

    function updateWaveState(isPlaying) {
      if (!smoothWave || !waveStatusLabel) return;
      smoothWave.classList.toggle("active", isPlaying);
      smoothWave.classList.toggle("paused", !isPlaying);
      waveStatusLabel.textContent = isPlaying
        ? "Playing • Tap to pause"
        : (wantsPlay ? "Tap anywhere to play" : "Paused • Tap to play");
    }

    function attemptAutoplay() {
      if (!bgMusic || !wantsPlay) return;
      bgMusic.play()
        .then(() => updateWaveState(true))
        .catch(() => updateWaveState(false));
    }

    function toggleAudio() {
      if (!bgMusic) return;
      if (!bgMusic.paused) {
        wantsPlay = false;
        bgMusic.pause();
        updateWaveState(false);
      } else {
        wantsPlay = true;
        bgMusic.play()
          .then(() => updateWaveState(true))
          .catch(() => updateWaveState(false));
      }
    }

    if (bgMusic) {
      bgMusic.addEventListener("play", () => updateWaveState(true));
      bgMusic.addEventListener("pause", () => updateWaveState(false));
    }

    window.addEventListener("DOMContentLoaded", attemptAutoplay);
    window.addEventListener("load", attemptAutoplay);
    ["pointerdown", "keydown", "touchstart", "scroll"].forEach((ev) => {
      window.addEventListener(ev, () => {
        if (wantsPlay && bgMusic && bgMusic.paused) {
          bgMusic.play().then(() => updateWaveState(true)).catch(() => {});
        }
      }, { once: true, passive: true });
    });

    const shiftStates = ["On shift", "Active", "Standby", "Off shift"];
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

    function showToast(msg) {
      toast.textContent = msg;
      toast.classList.add("visible");
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove("visible"), 1900);
    }

    function copyText(text, msg) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => showToast(msg)).catch(() => showToast(msg));
      } else {
        showToast(msg);
      }
    }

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

    function openZiroInfo() { ziroInfoModal.classList.add("open"); }
    function closeZiroInfo() { ziroInfoModal.classList.remove("open"); }

    function openIgAction(item) {
      actionPic.src = item.avatar;
      actionPic.onerror = () => { actionPic.src = item.fallback; };
      actionHandle.textContent = item.handle;
      actionDmLink.href = `https://ig.me/m/${item.username}`;
      actionProfileLink.href = item.url;
      igActionModal.classList.add("open");
    }

    function closeIgAction() { igActionModal.classList.remove("open"); }

    function openQr(item) {
      modalPic.src = item.avatar;
      modalPic.onerror = () => { modalPic.src = item.fallback; };
      modalHandle.textContent = item.handle;
      qrBox.innerHTML = buildQrSvg(item.url);
      modalIgLink.href = item.url;
      qrModal.classList.add("open");
    }

    function closeQr() { qrModal.classList.remove("open"); }

    ziroInfoModal.addEventListener("click", (e) => { if (e.target === ziroInfoModal) closeZiroInfo(); });
    igActionModal.addEventListener("click", (e) => { if (e.target === igActionModal) closeIgAction(); });
    qrModal.addEventListener("click", (e) => { if (e.target === qrModal) closeQr(); });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        closeNoteModal();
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
      showToast(`${accounts[idx].handle} • ${shiftStates[accounts[idx].shiftIndex]} • Just now`);
      renderNow(false);
    }

    function refreshShiftLabelsInPlace() {
      document.querySelectorAll(".shift-chip[data-idx]").forEach((btn) => {
        const idx = Number(btn.dataset.idx);
        if (accounts[idx]) btn.textContent = getShiftLabel(accounts[idx]);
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
                <img
                  class="avatar-img"
                  src="${item.avatar}"
                  alt="${item.handle}"
                  onerror="this.src='${item.fallback}'"
                />
              </div>
              <span class="status-badge ${isOnline ? "" : "offline"}"></span>
            </div>
            <div class="info">
              <div class="handle-line">
                <span class="handle-txt">${item.handle}</span>
                ${item.verified ? checkSvg : ""}
              </div>
              <div class="meta-line">
                <button class="status-chip ${isOnline ? "online" : "offline"}" type="button">
                  <span class="dot-sm" style="background:${isOnline ? "#10b981" : "#94a3b8"};"></span>
                  ${isOnline ? "Online" : "Offline"}
                </button>
                <span class="vibe-tag">${item.vibe}</span>
                <button class="shift-chip" data-idx="${item._idx}" type="button">${shiftLabel}</button>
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
    return render_template_string(HTML_PAGE, current_note=read_shared_note())


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
