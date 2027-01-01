# Noi — search visibility, creator trust and growth

**Scope:** public product discovery, creator onboarding, support reputation and evidence-based measurement. This guide does not claim rankings, downloads, conversion or revenue have already improved.

## Product positioning
An offline-first desktop video player and look-development workstation for video playback, image looks, lens profiles, motion tools and local media review.

**Audience:** video editors, filmmakers, colorists, cinematographers, creators and technical media reviewers.

**Search intent:** install and configure the offline player, play supported media, apply local LUTs, inspect lens profiles, navigate the six workspaces and troubleshoot playback dependencies.

**Topic cluster:** offline video player; look development workstation; LUT color workflow; lens profile tools; local video review desktop app.

**Product truth guardrail:** Noi is a local desktop application. Do not imply a hosted video service, cloud media library or browser-based editor. State FFplay/FFmpeg, Python, Pillow and supported desktop requirements accurately. Keep local media private.

## SEO and Google Visibility
Noi has no public HTML product landing page in the current repository inventory. Its public discovery surface is therefore the README, translated READMEs, install/build guides, feature matrix, changelog, release packages and screenshots. Do not turn the local desktop application into a web editor purely for SEO.

- Keep README, installation instructions, supported dependency versions, feature matrix, release notes and build instructions consistent.
- Publish useful guides for installing FFmpeg/FFplay, opening local clips, navigating the Player/Image/Look/Lens/Motion/Tools workspaces, importing LUTs, understanding lens profiles and exporting review notes.
- Use real screenshots from the shipped application, with captions that explain a user task and alt text for accessible documentation.
- Distinguish built-in tools from optional external dependencies and planned capabilities. Avoid broad unsupported claims such as “supports every codec”.
- Give each public guide a unique title, summary, semantic heading hierarchy and links to the tested steps. Do not generate thin pages or repeat keywords.
- If a public product site is created later, use unique metadata and structured data limited to visible facts. Confirm its production domain before setting canonical URLs or sitemap; then verify it with Google Search Console.

## Bots and local-data boundaries
Public documentation and release notes may be indexed. Private footage, filenames, local media paths, LUTs or profile collections with restricted rights, personal client material, internal logs and desktop-workbench states must not be published or indexed. If any local interface is ever hosted publicly, use page-level `noindex,nofollow` and access control. `robots.txt` is not a privacy boundary.

## AMP
AMP does not apply to the offline desktop player. Do not build an AMP clone or browser editor. For future help articles, ordinary responsive HTML is the default; AMP is optional only for a genuine editorial delivery need and does not guarantee a ranking boost.

## SERM — support and reputation
Use verified issues, release notes, dependency requirements and reproducible playback reports as the support record. For a media issue, capture app version, OS, FFmpeg/FFplay version, codec/container, playback path and expected vs actual behavior. Do not ask users to upload private footage publicly. Do not fabricate reviews, creator endorsements or codec compatibility claims.

## SMM — creator education
Publish real demonstrations: open a local file, review a clip, apply an included LUT, inspect a lens profile, and describe the actual export/review flow. Use sample media that is licensed for distribution. Link to tested install steps and the release page, use UTM tags and participate in relevant creator communities without mass posting or bought engagement.

## CRM and creator lifecycle
Keep the offline workflow account-free unless a real online feature is added. Collect contacts only after explicit opt-in for releases, support or beta invitations. Use pseudonymous IDs in the measurement workbook; keep direct contact data and any client/media information out of it. Store contact details in an approved CRM with consent, purpose, access controls and retention rules. Lifecycle: visitor → opted-in creator → qualified evaluator → active user → contributor / customer.

## ROI and KPIs
For an offline desktop application, measure successful installation, first clip opened, first review completed, repeated sessions, support requests resolved and contributor activity. Do not equate downloads with recurring use.
- CTR = clicks / impressions.
- Activation = first successful playback / eligible onboarding sessions.
- CAC = attributable marketing/sales cost / new customers.
- ROAS = attributed revenue / advertising spend.
- ROI = (attributed gross profit − attributable campaign cost) / attributable campaign cost.
Account for support and distribution costs and use a defined attribution window. When there is no revenue model or attribution, report adoption and support cost separately instead of inventing monetary ROI.

## Google Sheets workbook
Copy `growth/google_sheets_dashboard.gs` into **Extensions → Apps Script** in a new Google Sheet and run `setupGrowthWorkbook()`. It creates Campaigns, CRM, Reputation, Content and Dashboard tabs and calculates CTR, lead rate, CAC, ROAS and gross-profit ROI. The script only uses the active spreadsheet and sends no data to an external service. Use consistent UTM values. Never place local media filenames, full paths, private footage details, passwords or personal contact information in the sheet.

## Audit and rollout
Run `python growth/search_visibility_audit.py` from the repository root. There are no public `site/` or `product-site/` HTML pages in the current inventory, so the tool will report that the web-page audit was skipped; README and release-document accuracy remain the relevant discovery checks.

1. Verify dependencies, platform notes and current feature availability.
2. Publish one install guide and one real desktop workflow walkthrough.
3. Use sanitized/licensed sample media and screenshots.
4. Add a public landing page only when there is a real product publishing requirement.
5. Review installation-to-first-playback conversion, repeat use and support issues monthly.

**Primary conversion:** A creator installs Noi, opens a local clip, applies a documented look/lens workflow and completes a review session.


## 2027 market positioning, enterprise offer and competitive plan

### Market position
Position Noi as an **offline-first video review and look-development workstation for creators who want their media workflow to remain local**. Its specific value is the combination of local playback, visual look workspaces, LUT resources, lens profiles and review-oriented tools—not a claim to replace a full nonlinear editor or color-finishing suite.

**Primary buyers:** independent filmmakers, video editors, cinematographers, colorists, small post-production teams and privacy-conscious reviewers. **Daily users:** creators reviewing local footage and applying repeatable visual references.

### Competitive frame
mpv is a flexible, high-quality open-source player; DaVinci Resolve offers a much broader professional editing and color-grading environment. Noi should complement these tools with a focused local review/look-development experience and accessible workspaces, not compete on codec breadth, editing depth or Hollywood finishing capability. References: [mpv](https://mpv.io/), [DaVinci Resolve Color](https://www.blackmagicdesign.com/products/davinciresolve/#color).

### Commercial packaging
- **Personal:** offline playback, currently shipped workspaces and included look/lens resources.
- **Creator Pro (future commercial package):** expanded supported workflows, managed profile libraries, professional support and documented release updates.
- **Studio License:** team deployment, approved LUT/lens resource bundles, offline installation support and internal workflow documentation.

Do not charge for rights to third-party LUTs or profile assets without checking redistribution licenses. Do not imply that optional AI/upscaling capabilities are installed when they require separate local backends.

### SaaS fit and revenue model
Noi should remain **offline-first and account-free for core playback**. SaaS is not the product's primary value. More credible commercial paths are a desktop Pro license, studio/team license, professionally curated lawful resource packs and support. Optional cloud collaboration may be considered later, but it must not upload footage or client media by default. A local-only product is a differentiator, not a limitation to hide.

### SEO and conversion architecture
Create a pillar page for offline video review and look development, with task pages for FFmpeg/FFplay setup, local video playback, LUT workflows, lens profiles, review workspace navigation and media troubleshooting. Target phrases: offline video player for creators, local video review workstation, LUT look development software, lens profile workstation, privacy-first video review, FFplay desktop application. Use real screenshots, supported-codec/dependency documentation and licensed sample footage. Conversion action: install → open a local clip → apply a look/profile → complete a review session.

### Market activity: first 90 days
1. **Days 1–30:** publish a setup guide and a real-screen workflow demo showing playback, look application and lens-profile review.
2. **Days 31–60:** distribute a lawful sample footage/LUT exercise, publish three task-focused tutorials and invite colorists/filmmakers to review workflow usability.
3. **Days 61–90:** release a creator-focused update, publish a studio/offline workflow case study only with permission and document compatibility issues found by testers.

### Growth scorecard
Track installation success, first clip opened, first review completed, time to first playback, repeat sessions, crash-free playback sessions, guide completion, support requests and qualified creator/studio evaluations. Do not treat downloads as active users.

### Proof gates
Publish exact platform/dependency versions, codec/container support and the current boundary between Python/Tk frontend and native C++ helper. Never claim a complete C++/Vulkan renderer, universal format coverage or installed AI scaling without evidence.