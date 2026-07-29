---
name: Sparkle & Shine Jewellery Store
colors:
  surface: '#fff8f7'
  surface-dim: '#e6d7d5'
  surface-bright: '#fff8f7'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#fff0ef'
  surface-container: '#faeae9'
  surface-container-high: '#f5e5e3'
  surface-container-highest: '#efdfdd'
  on-surface: '#221a19'
  on-surface-variant: '#544341'
  inverse-surface: '#372e2d'
  inverse-on-surface: '#fdedeb'
  outline: '#877270'
  outline-variant: '#dac1bf'
  surface-tint: '#954742'
  primary: '#2a0002'
  on-primary: '#ffffff'
  primary-container: '#4a0e0e'
  on-primary-container: '#cc726d'
  inverse-primary: '#ffb3ad'
  secondary: '#715858'
  on-secondary: '#ffffff'
  secondary-container: '#fcdbda'
  on-secondary-container: '#775e5e'
  tertiary: '#210802'
  on-tertiary: '#ffffff'
  tertiary-container: '#3b1c12'
  on-tertiary-container: '#af8172'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffdad7'
  primary-fixed-dim: '#ffb3ad'
  on-primary-fixed: '#3d0506'
  on-primary-fixed-variant: '#77302d'
  secondary-fixed: '#fcdbda'
  secondary-fixed-dim: '#debfbe'
  on-secondary-fixed: '#281717'
  on-secondary-fixed-variant: '#574141'
  tertiary-fixed: '#ffdbd0'
  tertiary-fixed-dim: '#efbbaa'
  on-tertiary-fixed: '#30130a'
  on-tertiary-fixed-variant: '#633d31'
  background: '#fff8f7'
  on-background: '#221a19'
  surface-variant: '#efdfdd'
typography:
  display-lg:
    fontFamily: Playfair Display
    fontSize: 64px
    fontWeight: '600'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Playfair Display
    fontSize: 40px
    fontWeight: '600'
    lineHeight: '1.2'
  headline-lg:
    fontFamily: Playfair Display
    fontSize: 32px
    fontWeight: '500'
    lineHeight: '1.3'
  headline-md:
    fontFamily: Playfair Display
    fontSize: 24px
    fontWeight: '500'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Hanken Grotesk
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Hanken Grotesk
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-caps:
    fontFamily: Hanken Grotesk
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.0'
    letterSpacing: 0.1em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1440px
  gutter: 24px
  margin-desktop: 80px
  margin-mobile: 20px
---

## Brand & Style
The brand personality is rooted in "Understated Opulence." It targets a discerning audience looking for investment pieces and heirloom-quality jewellery. The UI must evoke a sense of calm, exclusivity, and tactile quality, mimicking the experience of a high-end physical boutique.

The design style is **Luxury Minimalism with a focus on Editorial Clarity**. It avoids the clutter of traditional e-commerce in favor of generous whitespace, high-contrast typography, and a "gallery-first" approach. Key visual identifiers include thin, hairline borders, soft atmospheric depth, and a deliberate pace in navigation. Every element is designed to frame the product photography, treating every earring or necklace like a piece of fine art.

## Colors
The palette is centered on a warm, "champagne and velvet" aesthetic. 

- **Primary & Secondary:** Deep Maroon and Rich Chocolate provide the weight and "grounding" for the design. These are used for primary text, deep-tinted overlays, and high-impact accents.
- **Highlights:** Rose Gold and Gold are reserved for interactive elements and small "prestige" accents like price tags or special badges.
- **Backgrounds:** A warm Cream serves as the primary canvas to prevent the "sterile" feeling of pure white, while Off-White is used for subtle section differentiation.

## Typography
Typography is the cornerstone of this design system’s luxury feel. 

**Playfair Display** is used for all headlines. Its high-contrast strokes and elegant serifs communicate heritage and craftsmanship. For large displays, tight letter spacing is used to create a more "editorial" look.

**Hanken Grotesk** provides a sharp, contemporary counterpoint for body text and functional UI labels. It offers exceptional legibility while maintaining a sophisticated, modern edge. All labels and overlines should use the `label-caps` style with increased letter spacing to signal a "premium" categorical hierarchy.

## Layout & Spacing
The layout follows a **Fluid Grid with Generous Padding**. Elements are given room to "breathe," ensuring that the eye is never overwhelmed. 

- **Desktop:** A 12-column grid with wide 80px outer margins. Use "white-space traps" (intentionally empty columns) in product descriptions to create an asymmetrical, high-fashion look.
- **Mobile:** A 4-column grid with 20px margins. Product cards should often be displayed 1-per-row or in a staggered 2-column layout to maintain image impact.
- **Rhythm:** Spacing follows an 8px base unit. Use larger leaps in vertical spacing (e.g., 80px, 120px) between sections to signal a change in narrative.

## Elevation & Depth
This design system uses a "Soft Layering" approach to depth. Instead of aggressive drop shadows, we use:

- **Ambient Tints:** Surfaces on top of the cream background use very slight opacity shifts or the Off-White color to indicate elevation.
- **Soft Diffusion:** When shadows are used (primarily on "Add to Cart" buttons or floating product cards), they are highly diffused (24px+ blur), low-opacity (8-10%), and tinted with the Primary Maroon color rather than pure black.
- **Hairline Borders:** 0.5pt or 1pt borders in a muted Gold or Chocolate Brown define boundaries without adding visual weight.

## Shapes
The shape language is refined and organic. 

A **8px to 12px corner radius** (Level 2) is applied to all primary containers and buttons. This softening of the geometry removes the "industrial" feel and makes the interface feel more approachable and feminine. 

Interactive elements like "Quick View" buttons or "Wishlist" hearts should utilize the `rounded-xl` setting to create a pill-like, tactile sensation.

## Components
- **Buttons:** Primary buttons use a solid Gold (#D4AF37) fill with Maroon text. Secondary buttons use a hairline Maroon border with a Cream background. Hover states should involve a subtle scale-up (1.02x) rather than a drastic color change.
- **Cards:** Product cards are borderless with a soft-focus shadow on hover. The image should occupy 80% of the card area, with typography centered underneath.
- **Input Fields:** Use "Underline" style inputs instead of full boxes for a more elegant, minimal look. The label should float above the line in the `label-caps` style.
- **Chips/Filters:** Pill-shaped with a very light Rose Gold tint.
- **Imagery:** All product photos must use consistent, warm-toned lighting with soft-shadow environments. Lifestyle shots should incorporate "blurred foregrounds" to create a sense of depth and luxury.
- **Navigation:** The header should be transparent on scroll, becoming a semi-opaque Cream blur once the user moves down the page.