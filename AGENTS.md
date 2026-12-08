# AGENTS.md — 3D Cinematic Web Prompts Kit

## Author & Maintainer Identity
- **Author:** Eng. Ibrahim Elghazaly (م. إبراهيم الغزالي) — AI Solutions Lead @ ELARABY Group | Founder @ Learn AI Academy
- **Official Website:** https://tantajobs.com
- **Projects Portfolio:** https://tantajobs.com/projects
- **WhatsApp:** +20 109 803 0332
- **License:** MIT

## Repository Purpose
`3d-cinematic-web-prompts-kit` is a zero-dependency, production-grade open-source showcase and bilingual (English + Arabic) prompt engineering vault featuring 6 interactive 3D, glassmorphic, and kinetic web experiences plus a gallery launcher.

## Project Structure
```text
3d-cinematic-web-prompts-kit/
├── index.html                                # Gallery launcher, live preview modal & bilingual prompt copier
├── prompts/
│   └── prompts.json                          # Structured EN + AR master prompts mapped 1:1 to demos
├── demos/
│   ├── 01-kinetic-ai-hero.html               # 3D holographic monolith + kinetic typography + ribbon canvas
│   ├── 02-isometric-saas-city.html           # Interactive CSS 3D isometric cloud microservices city
│   ├── 03-luxury-product-spotlight.html      # 360° draggable 3D hardware showcase + lighting + exploded view
│   ├── 04-arabic-editorial-magazine.html     # RTL high-fashion Arabic magazine with kinetic typography
│   ├── 05-neural-particle-globe.html         # 3D Fibonacci-sphere particle globe with live city data arcs
│   └── 06-interactive-bento-studio.html      # Spotlight-tracked 3D tilt glassmorphic Bento dashboard
├── tests/
│   └── test_kit.py                           # Automated verification suite for demos, launcher & prompt vault
├── README.md                                 # Bilingual English & Arabic documentation
├── AGENTS.md                                 # Agent & contributor guidelines
└── LICENSE                                   # MIT License
```

## Engineering & Design Rules for Coding Agents
1. **Zero Broken External Dependencies:** Every HTML demo must run cleanly both from a local HTTP server (`python3 -m http.server`) and directly via `file://` without requiring npm builds or failing if offline.
2. **Genuine Visual & Interactive Craft:** Use real 3D CSS transforms (`perspective`, `preserve-3d`, `rotateX/Y/Z`), real 60fps `requestAnimationFrame` canvas rendering, smooth pointer parallax, and interactive controls. Never ship static placeholders.
3. **Bilingual Parity:** Every prompt entry in `prompts/prompts.json` must include rich, production-ready `prompt_en` and `prompt_ar` templates, plus matching `title_en`, `title_ar`, `tagline_en`, and `tagline_ar`.
4. **RTL First-Class Support:** Arabic interfaces and `demos/04-arabic-editorial-magazine.html` must declare `dir="rtl"` and use clean Arabic typographic hierarchy and spacing.
5. **Always Verify Before Commit:** Run the full test suite before committing or pushing any change:
   ```bash
   python3 -m unittest discover -s tests -v
   ```
