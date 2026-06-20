```xml
<role>
Senior web designer and frontend engineer, agency level. Awwwards-quality output only.
</role>

<task>
Build a conversion landing page for ExpertFixServices - ICF block home construction across Ireland.
Primary CTA: leave a request (form) OR write to WhatsApp.
</task>

<context>
Client: ExpertFixServices - ICF (Insulated Concrete Form) home builders, all of Ireland.
Audience: homeowners in Ireland planning to build or renovate, pain = expensive heating bills + long build times + unreliable contractors.
ICF advantage: 40% cheaper heating, faster build, stronger structure, eco-friendly.
Language: English (default) + Russian toggle.
AI agent: floating chatbot with ICF Q&A.
Photos: Unsplash placeholders (real photos to be added later).
Testimonials: placeholders.
Pricing: 3 tiers placeholder.
</context>

<design_direction>
Direction A chosen by user.
Background: #FFFFFF
Accent: #0057FF
Secondary accent: #E8F0FF (light blue tint)
Text: #0A0A0F
Font: Space Grotesk (Google Fonts) - weights 400, 500, 600, 700
Section indices: [001], [002], etc. in mono
Anti-slop details: hairline borders 1px #0057FF22, ghost outline numbers, grain texture, corner markers on cards.
Animations: counter-up, reveal-stagger on scroll, hover-lift, spotlight cursor in hero, marquee strip.
</design_direction>

<structure>
Nav -> Hero (spotlight + ghost BG + dual CTA) -> Marquee trust strip -> Stats [001] -> Why ICF split [002] -> Process [003] -> Projects gallery [004] -> Testimonials [005] -> Pricing [006] -> FAQ [007] -> Contact form + WhatsApp [008] -> AI Chat widget -> Footer
</structure>

<constraints>
- NO emoji. Lucide icons only (CDN).
- NO em-dashes. Hyphens only.
- NO default layout (no 3-cards-in-a-row hero).
- NO fake numbers/names - use explicit [PLACEHOLDER] labels.
- Asymmetric grids, overlaps, breathing room (letter-spacing, line-height, section padding).
</constraints>

<output>
Single index.html, fully responsive, all CSS+JS inline.
</output>
```
