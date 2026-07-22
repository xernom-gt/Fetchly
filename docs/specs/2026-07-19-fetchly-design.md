# Fetchly — Video Downloader Design Spec

> **Tagline**: Paste. Pick. Download. Done.
> **Date**: 2026-07-19
> **Status**: Draft — Awaiting Review

---

## 1. Overview

Fetchly adalah video downloader SaaS yang memungkinkan user mendownload video dari TikTok, Instagram, dan YouTube hanya dengan paste link. Berbeda dari kompetitor yang UI-nya berantakan dan penuh iklan spam, Fetchly hadir dengan tampilan **clean minimalist** yang terasa premium dan trustworthy.

### Target User
- Siapa saja yang ingin download video dari sosial media
- User HP kentang yang butuh app ringan
- User yang muak dengan downloader penuh iklan dan tombol fake

### Diferensiasi dari Kompetitor
- **One-paste experience** — Paste link → otomatis detect platform → preview + resolusi → download
- **UI premium & clean** — Tidak terasa seperti web abal-abal
- **Auto-detect platform** — Tidak perlu pilih platform manual
- **Ringan** — Dioptimasi untuk HP low-end / koneksi lambat

---

## 2. Tech Stack

| Layer | Teknologi | Alasan |
|-------|-----------|--------|
| **Backend** | Python 3.11+ / FastAPI | Async, cepat, integrasi native dengan yt-dlp |
| **Video Engine** | yt-dlp | Library paling mature untuk extract video URLs |
| **Database** | SQLite | Zero config, ringan, cukup untuk MVP |
| **Frontend** | SvelteKit | Bundle size paling kecil, compile ke vanilla JS |
| **Styling** | Vanilla CSS | Tidak ada framework CSS tambahan — ringan |
| **Mobile** | Capacitor | Wrap web app jadi Android app |
| **Iklan** | Google AdSense (web) / AdMob (Android) | Bisa blokir kategori judol |

---

## 3. Arsitektur

### 3.1 Alur Utama

```
┌─────────────┐     POST /api/extract      ┌──────────────┐
│   Frontend   │ ─────────────────────────► │   FastAPI     │
│  (SvelteKit) │                            │   Backend     │
│              │ ◄───────────────────────── │              │
└─────────────┘   { title, thumbnail,       │  ┌─────────┐ │
       │            formats[], direct_urls } │  │  yt-dlp  │ │
       │                                    │  └─────────┘ │
       ▼                                    │  ┌─────────┐ │
  User klik                                 │  │ SQLite   │ │
  download                                  │  └─────────┘ │
       │                                    └──────────────┘
       ▼
  Browser download
  langsung dari
  source (direct link)
```

### 3.2 Konsep: Direct Link (Simple)

1. User paste link di frontend
2. Frontend kirim POST `/api/extract` ke backend
3. Backend pakai yt-dlp untuk extract:
   - Judul video
   - Thumbnail URL
   - List format/resolusi yang tersedia
   - Direct download URL untuk setiap resolusi
4. Frontend tampilkan preview + pilihan resolusi
5. User klik download → browser langsung download dari source server
6. Tidak ada file yang disimpan di server Fetchly

### 3.3 Kenapa Direct Link?
- **Server tidak kena beban download** — hemat bandwidth & biaya
- **Tidak perlu storage** — tidak perlu cleanup cron
- **Tidak perlu background worker** — arsitektur tetap simple
- **Easy maintenance** — 1 server FastAPI saja

---

## 4. API Design

### 4.1 Endpoints

```
POST   /api/extract          — Extract video info dari URL
GET    /api/history           — Get download history (local/session-based)
GET    /api/formats/{url}     — Get available formats untuk URL
GET    /api/health            — Health check
```

### 4.2 Request/Response

**POST /api/extract**

Request:
```json
{
  "url": "https://www.tiktok.com/@user/video/123456"
}
```

Response:
```json
{
  "success": true,
  "data": {
    "id": "abc123",
    "title": "Video Title",
    "thumbnail": "https://...",
    "duration": 30,
    "platform": "tiktok",
    "author": "username",
    "formats": [
      {
        "quality": "1080p",
        "format": "mp4",
        "filesize": 15000000,
        "url": "https://direct-download-url..."
      },
      {
        "quality": "720p",
        "format": "mp4",
        "filesize": 8000000,
        "url": "https://direct-download-url..."
      },
      {
        "quality": "480p",
        "format": "mp4",
        "filesize": 4000000,
        "url": "https://direct-download-url..."
      }
    ]
  }
}
```

---

## 5. Platform Support

### MVP (Phase 1-2):
- ✅ TikTok (video)
- ✅ Instagram (reels, posts)
- ✅ YouTube (video)

### Future:
- Twitter/X
- Facebook
- Pinterest

---

## 6. Monetisasi

| Tier | Fitur |
|------|-------|
| **Free** | Unlimited download, max 720p, 1x high-res download/hari, ada iklan |
| **Premium** | Unlimited download, semua resolusi, no ads, 7 hari free trial |

### Iklan
- Web: Google AdSense
- Android: Google AdMob
- Kategori **gambling/judol diblokir** via AdSense/AdMob blocking controls
- Placement: banner di bawah search bar, interstitial setelah download ke-3

---

## 7. UI/UX Design

### 7.1 Design System

- **Style**: Clean minimalist
- **Colors**: Dominan putih (#FAFAFA), accent soft blue (#4A90D9), text dark (#1A1A2E)
- **Typography**: Inter (Google Fonts) — clean, modern, highly readable
- **Border radius**: 12px (rounded, friendly)
- **Shadows**: Subtle, soft shadows untuk depth
- **Spacing**: Generous whitespace

### 7.2 Halaman Utama

```
┌─────────────────────────────────────────┐
│              🎬 Fetchly                  │
│     Paste. Pick. Download. Done.         │
│                                          │
│  ┌─────────────────────────────────────┐ │
│  │  Paste video link here...        📋 │ │
│  └─────────────────────────────────────┘ │
│                                          │
│  Supports: TikTok • Instagram • YouTube  │
│                                          │
│  ┌─ Video Preview ─────────────────────┐ │
│  │  🖼️ [Thumbnail]     Title Here     │ │
│  │                      @author        │ │
│  │                      0:30 duration  │ │
│  ├─────────────────────────────────────┤ │
│  │  ○ 1080p (15 MB)    ⬇️ Download    │ │
│  │  ● 720p  (8 MB)     ⬇️ Download    │ │
│  │  ○ 480p  (4 MB)     ⬇️ Download    │ │
│  └─────────────────────────────────────┘ │
│                                          │
│  ┌─ Recent Downloads ─────────────────┐ │
│  │  📹 Video 1    TikTok    720p      │ │
│  │  📹 Video 2    YouTube   1080p     │ │
│  └─────────────────────────────────────┘ │
│                                          │
│           [Ad Banner - AdSense]          │
└─────────────────────────────────────────┘
```

### 7.3 Optimasi HP Kentang

- **No heavy animations** — Hanya CSS transitions ringan (opacity, transform)
- **Lazy load images** — Thumbnail di-load pakai `loading="lazy"`
- **Minimal JS bundle** — SvelteKit compile ke vanilla JS, target < 50KB gzipped
- **No external CSS framework** — Vanilla CSS only
- **System font fallback** — Inter dengan fallback ke system font
- **Skeleton loading** — Bukan spinner, tapi skeleton placeholder yang ringan
- **No auto-play video preview** — Hemat data & RAM
- **Responsive mobile-first** — Layout utama didesain untuk mobile dulu
- **Service Worker** — Cache static assets untuk load instan setelah visit pertama
- **Compress images** — Thumbnail di-resize server-side kalau perlu

---

## 8. Fitur MVP

### Must Have (V1):
1. ✅ Input field untuk paste link
2. ✅ Auto-detect platform (TikTok/IG/YT)
3. ✅ Extract video info (title, thumbnail, duration, author)
4. ✅ Tampilkan pilihan resolusi dengan file size
5. ✅ Direct download link per resolusi
6. ✅ Download history (session-based, localStorage)
7. ✅ Responsive design (mobile-first)
8. ✅ Preview video (thumbnail + info, bukan video player)

### Nice to Have (V2):
- Auth (login/register)
- Cloud-based history
- Batch download (multiple links)
- Premium tier + payment integration
- Android app (Capacitor)
- Admin dashboard

---

## 9. Struktur Project

```
VidDownloader/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── config.py            # Settings & configuration
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py       # Pydantic models (request/response)
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── extractor.py     # yt-dlp wrapper service
│   │   │   └── platform_detector.py  # URL platform detection
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes.py        # API route handlers
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── validators.py    # URL validation helpers
│   ├── requirements.txt
│   ├── Dockerfile
│   └── tests/
│       ├── __init__.py
│       ├── test_extractor.py
│       └── test_routes.py
│
├── frontend/
│   ├── src/
│   │   ├── routes/
│   │   │   ├── +page.svelte     # Main page
│   │   │   └── +layout.svelte   # Root layout
│   │   ├── lib/
│   │   │   ├── components/
│   │   │   │   ├── SearchBar.svelte
│   │   │   │   ├── VideoPreview.svelte
│   │   │   │   ├── FormatSelector.svelte
│   │   │   │   ├── DownloadHistory.svelte
│   │   │   │   └── AdBanner.svelte
│   │   │   ├── stores/
│   │   │   │   └── history.js   # Download history store
│   │   │   └── api/
│   │   │       └── client.js    # API client
│   │   └── app.css              # Global styles & design system
│   ├── static/
│   │   └── favicon.png
│   ├── package.json
│   └── svelte.config.js
│
├── docs/
│   └── specs/
│       └── 2026-07-19-fetchly-design.md   # This file
│
├── .gitignore
└── README.md
```

---

## 10. Implementation Phases

### Phase 1: Backend Architecture & Core API 🔧
> **Fokus**: Fondasi backend yang solid dan ringan

- Setup project Python + FastAPI
- Konfigurasi environment (pyproject.toml / requirements.txt)
- Implement `config.py` — settings management
- Implement `platform_detector.py` — detect URL platform (regex-based)
- Implement `extractor.py` — yt-dlp wrapper untuk extract video info
- Implement `schemas.py` — Pydantic request/response models
- Implement `routes.py` — API endpoints (extract, formats, health)
- Implement `validators.py` — URL validation
- Setup SQLite untuk history
- Error handling & response formatting
- Unit tests untuk extractor & routes
- Dockerfile untuk deployment

### Phase 2: Frontend — SvelteKit UI ✨
> **Fokus**: UI clean minimalist yang ringan untuk HP kentang

- Setup SvelteKit project
- Design system — CSS variables, typography, colors
- `SearchBar.svelte` — Input + paste button + auto-detect
- `VideoPreview.svelte` — Thumbnail + info display
- `FormatSelector.svelte` — Pilihan resolusi + download buttons
- `DownloadHistory.svelte` — Session-based history (localStorage)
- Loading states — Skeleton placeholders (bukan spinner)
- Error states — Friendly error messages
- Responsive mobile-first layout
- Performance optimization (lazy load, minimal bundle)
- Connect ke backend API
- Cross-browser testing

### Phase 3: Integration & Polish 🔗
> **Fokus**: Gabungkan backend + frontend, polish UX

- API integration testing
- CORS configuration
- Rate limiting (basic, untuk prevent abuse)
- SEO meta tags
- Favicon & branding assets
- Error boundary & fallback UI
- Performance audit (Lighthouse score target > 90)
- PWA setup (Service Worker untuk offline caching)

### Phase 4: Monetisasi & Deployment 💰
> **Fokus**: Iklan, deploy, go live

- Google AdSense integration (web)
- Ad placement (banner, non-intrusive)
- Kategori blocking (no judol)
- Deploy backend (Railway / Render / VPS)
- Deploy frontend (Vercel / Netlify)
- Domain setup
- SSL & security headers
- Monitoring & logging

### Phase 5: Android App 📱
> **Fokus**: Wrap web app jadi Android app

- Capacitor setup
- Android-specific adjustments
- AdMob integration
- Play Store preparation
- APK build & testing

### Phase 6: Premium Tier & Auth 👑
> **Fokus**: Monetisasi lanjutan

- Auth system (login/register)
- Payment integration (Stripe / Midtrans untuk Indo)
- Premium features unlock
- User dashboard
- Cloud-based download history

---

## 11. Verification Plan

### Automated Tests
- `pytest` untuk backend unit tests
- `vitest` untuk frontend component tests
- API integration tests via `httpx`

### Manual Verification
- Test paste link dari TikTok, IG, YouTube
- Test download di berbagai resolusi
- Test di HP kentang (Chrome DevTools throttling: Slow 3G + 4x CPU slowdown)
- Lighthouse performance audit (target score > 90)
- Test responsive di berbagai screen size
