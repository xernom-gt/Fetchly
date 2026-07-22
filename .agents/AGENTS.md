# Fetchly — Personal Video Downloader & Portfolio

## Project Overview

Fetchly adalah personal video downloader & portofolio showcase — paste link TikTok/Instagram/YouTube, pilih resolusi (dari 360p hingga 4K Ultra HD), download langsung tanpa iklan, tanpa gembok/paywall, dan tanpa batasan. Clean minimalist UI yang sangat ringan untuk HP kentang maupun PC.

**Design Spec**: [2026-07-19-fetchly-design.md](./docs/specs/2026-07-19-fetchly-design.md)

## Aturan Wajib untuk Agent

> ⚠️ **WAJIB DIIKUTI oleh semua agent tanpa pengecualian.**

1. **Test setelah coding** — Selesai bikin code, WAJIB langsung test/jalankan. Jangan langsung claim selesai tanpa bukti code jalan.
2. **Fix bugs** — Kalau ada error/bug saat testing, perbaiki sendiri sampai benar-benar jalan. Jangan serahkan code yang masih error.
3. **Verify sebelum done** — Pastikan semua test pass, server bisa jalan, dan endpoint bisa diakses sebelum bilang "done".
4. **Jangan skip testing** — Tidak ada alasan untuk skip testing. Mau perubahan kecil atau besar, HARUS di-test.

## Tech Stack

- **Backend**: Python 3.11+ / FastAPI + yt-dlp + FFmpeg
- **Frontend**: SvelteKit + Vanilla CSS
- **Mobile**: Capacitor (Android)

## Architecture

Konsep **Direct Proxy Download Streaming** — backend mengekstrak metadata dari platform dan mengalirkan stream H.264 MP4 beresolusi tinggi langsung ke perangkat pengguna secara server-side proxy untuk menembus hotlink protection.

```
User paste link → FastAPI + yt-dlp extract info → Proxy download stream (H.264 MP4) → User auto-save file
```

## Performance Requirements (HP Kentang)

- Target JS bundle < 50KB gzipped
- No heavy CSS frameworks — vanilla CSS only
- No heavy animations — CSS transitions only (opacity, transform)
- Lazy load semua images (`loading="lazy"`)
- Skeleton loading states (bukan spinner)
- No auto-play video — hanya thumbnail statis
- Mobile-first responsive design
- Service Worker untuk cache static assets
- System font fallback (Inter → system fonts)
- Lighthouse score target > 90

## Implementation Phases

### Phase 1: Backend Architecture & Core API 🔧
> **Status**: Completed ✅
> **Fokus**: Fondasi backend yang solid dan ringan

### Phase 2: Frontend — SvelteKit UI ✨
> **Status**: Completed ✅
> **Fokus**: UI clean minimalist yang ringan

### Phase 3: Integration, Security & Codec Polish 🔗
> **Status**: Completed ✅
> **Fokus**: Direct proxy streaming, H.264 universal compatibility, 4K YouTube support, rate limit & security headers.

---

### Phase 4: Deployment & Portfolio Showcase 🚀
> **Status**: In Progress ⏳
> **Fokus**: Hosting gratis, GitHub repository setup, dokumentasi portofolio

**Deployment Stack (Gratis):**

| Layer | Platform | Detail |
|-------|----------|--------|
| Frontend | Vercel / Netlify (free) | Auto deploy dari Git, CDN global, zero config |
| Backend | Oracle Cloud Free (forever) / Railway / Render | ARM VM / VPS, 24/7 always-on |
| APK hosting | Oracle VM / GitHub Releases | Host file APK buatan sendiri |
| Repository | GitHub (Private/Public) | Setup `.gitignore`, `README.md` portofolio |

**Langkah Execution Phase 4:**
1. **GitHub Setup**: Finalisasi git commit, `.gitignore`, `.env.example`, dan `README.md`.
2. **Frontend Deployment (Vercel)**: Connect repo GitHub, atur `PUBLIC_API_URL` env.
3. **Backend Deployment (Oracle Cloud / Server)**: Systemd service FastAPI + Nginx reverse proxy + SSL Let's Encrypt.
4. **Verifikasi Online**: Uji coba live URL dari HP dan PC.

---

### Phase 5: Android App (Capacitor Mobile Build) 📱
> **Status**: Pending
> **Fokus**: Wrap ke APK Android pribadi via Capacitor untuk diinstall di HP sendiri/teman

- Capacitor setup & Android platform config
- Android-specific UI adjustments & splash icon
- Build APK signed release
- Dokumentasi install APK di HP sendiri
