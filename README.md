# NOM Yogurt & Home Ideas — static site

Static version of the display pages of thenomyogurt.com (home, about, menu, space, contact, FAQ).
Online reservation stays on the existing iChef link; the contact form is replaced by phone, email and LINE links.

## Use

1. `sh download-images.sh` — downloads the photos into `docs/assets/` (needs a network that can reach the old Wix media host).
2. `python3 build.py` — regenerates `docs/` from the page data in `build.py` (edit text there).
3. Push to GitHub, then Settings → Pages → Branch `main`, folder `/docs`.

## Before switching the domain

- Preview: https://tonghiuting-hash.github.io/nom-site/ . When thenomyogurt.com points here, set `BASE = ""` in `build.py`, rebuild and push.

- Old Wix URLs (`/aboutNOMYogurt/`, `/home-1-1/`, …) have stub pages that redirect with a canonical tag. GitHub Pages cannot send real 301s.
- Store, Wix Bookings, events, members and blog are not included; they stay on Wix until replaced.
- Photos and brand assets are owned by the shop. Decide a license for them before making the repository public.
