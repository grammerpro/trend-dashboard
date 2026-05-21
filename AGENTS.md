# AGENTS.md – Frontend Design System Baseline

## Design System Overview
- **Philosophy**: Light‑mode first, high‑contrast, accessible, minimalist.  
- **Core Libraries**:  
  - **Radix UI** primitives for accessible building blocks.  
  - **Tailwind CSS** utility‑first for rapid composition.  
  - **Semantic HTML** with minimal custom CSS (inspired by knadh/oat).  
- **Inspirations**:  
  - *shadcn/ui* – Design token discipline, Tailwind utilities, focus‑visible styles.  
  - *voltagent/awesome-design-md* – Structured DESIGN.md format with token sections.  
  - *knadh/oat* – Ultra‑light, zero‑dependency class naming and atomic utilities.

## Visual Aesthetic
- **Color Palette** (CSS custom properties):
  ```css
  :root {
    --color-primary: #0066ff;          /* primary actions */
    --color-secondary: #0099ff;         /* secondary actions */
    --color-bg: #f8f9fa;                /* page background */
    --color-surface: #ffffff;           /* cards, modals */
    --color-muted: #6c757d;             /* secondary text */
    --color-border: #e0e0e0;            /* subtle borders */
    --color-success: #28a745;           /* positive feedback */
    --color-error: #dc3545;             /* error states */
    --radius: 0.5rem;                  /* 8px */
    --spacing: 1rem;                   /* 16px base unit */
    --font-base: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  }
  ```
- **Spacing Scale** – use multiples of `var(--spacing)` (e.g., `0.5rem`, `1rem`, `1.5rem`, `2rem`). Margins/padding ≥ 1 rem for generous whitespace.  
- **Typography** – system UI stack, `1rem` = 16 px, headings: `1.125rem` (h2), `1.25rem` (h3), `1.5rem` (h4). Line‑height 1.5 for body, `1.2` for code.  
- **Layout** – mobile‑first; container max‑width 1200 px, centered with auto margins; use CSS Grid/Flexbox for 2‑column layouts on ≥ 640 px.

## Accessibility
- All interactive elements must be reachable via **Tab** and have a visible focus indicator (`outline: 2px solid var(--color-primary)` or `box-shadow: 0 0 0 3px rgba(0,102,255,0.2)`).  
- Use proper **ARIA roles/attributes**:  
  - Buttons: `role="button"`; provide `aria-label` if visible text is omitted.  
  - Links: `role="link"`; use descriptive link text or `aria-label`.  
  - Form controls: associate `<label>` with `id`, add `aria-describedby` for helper text.  
  - Color‑only cues must be supplemented with icons or text.  
- **Keyboard navigation** must meet WCAG 2.1 contrast (≥ 3:1) and be at least 44 × 44 px.

## Design Tokens
- **Naming convention**: `--token-name` describing function, not visual appearance.  
- **Token categories**:  
  - `color-primary`, `color-secondary`, `color-bg`, `color-surface`, `color-muted`, `color-border`  
  - `radius`, `spacing`, `font-base`  
- **Reference** these tokens when styling components; avoid hard‑coded hex values.

## Component Architecture
- **Base primitives** – Radix UI components (`Button`, `Card`, `Modal`, `List`) styled with Tailwind utilities.  
- **Example Button** (TSX):
  ```tsx
  import { Button } from "@radix-ui/react-button";

  export default function PrimaryButton({ children, ...rest }) {
    return (
      <Button
        variant="solid"
        className="bg-primary text-white hover:bg-secondary rounded-md shadow-sm"
        {...rest}
      >
        {children}
      </Button>
    );
  }
  ```
- **Responsive design** – mobile‑first breakpoints; use Tailwind responsive utilities (`sm:`, `md:`) to adjust grid columns, spacing, and typography.

## Code Quality & Automation
- **Linting** – ESLint + Prettier (`eslint-config-prettier`).  
- **Testing** – `@testing-library/react` for unit/integration tests.  
- **CI** – Run style‑checks, type‑checking (`mypy` for TS), and tests on each push; deploy component docs to GitHub Pages.  
- **Versioning** – Increment a `design-vX.Y` tag in `AGENTS.md` whenever tokens or layout rules change; update header comment with date.

## Documentation & Versioning
- All design decisions, token definitions, and component patterns live in `AGENTS.md`.  
- Header comment includes the last update date (`YYYY‑MM‑DD`) and a semantic version prefix (`design-v`).  
- When new patterns emerge, update `AGENTS.md` and commit with a clear message.

## Deployment
- Production build output → `/dist` → served via GitHub Pages from the `gh-pages` branch.  
- Cron job `trend-updater` automatically pushes design updates when `AGENTS.md` changes.

--- End of Document ---