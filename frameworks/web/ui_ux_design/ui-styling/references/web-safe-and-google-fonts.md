# Web Safe and Google Fonts Reference

Typography token mapping and font fallback stacks for canvas and web rendering.

## Standard Font Mappings

| Token / Category | Primary Font | Fallback Stack | Usage |
|---|---|---|---|
| `font-sans` | Inter, Roboto | system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif | UI controls, body text |
| `font-serif` | Merriweather, Playfair Display | Georgia, Cambria, "Times New Roman", Times, serif | Editorial, long-form titles |
| `font-mono` | JetBrains Mono, Fira Code | "SF Mono", Monaco, Inconsolata, "Courier New", monospace | Code blocks, data tables |
| `font-display` | Montserrat, Poppins | "Arial Black", Gadget, sans-serif | Hero headlines, banners |
| `font-arabic` | Cairo, Tajawal, Alexandria | "Segoe UI", Tahoma, Arial, sans-serif | Arabic RTL typography |

## Google Fonts Embed URL Patterns
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&family=Inter:wght@400;500;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
```
