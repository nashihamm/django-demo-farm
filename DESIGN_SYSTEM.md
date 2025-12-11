# 🎨 Apotek POS - Design System

## Overview
Modern, professional, and compact UI/UX design system untuk Django Unfold admin interface.

## Design Principles

### 1. **Clean & Spacious**
- Card-based layout dengan proper spacing
- Visual hierarchy yang jelas
- Breathable whitespace tanpa terasa kosong

### 2. **Professional Color Palette**
```css
Primary: #2563eb (Blue)
Success: #10b981 (Green)
Danger: #ef4444 (Red)
Warning: #f59e0b (Amber)
Neutrals: Gray scale 50-900
```

### 3. **Modern Typography**
- Font sizes: 0.75rem - 1.25rem
- Font weights: 400 (normal), 500 (medium), 600 (semibold)
- Line heights: 1.4 - 1.5 untuk readability

### 4. **Consistent Spacing**
```css
XS: 0.25rem (4px)
SM: 0.5rem (8px)
MD: 0.75rem (12px)
LG: 1rem (16px)
XL: 1.5rem (24px)
2XL: 2rem (32px)
```

## Key Features

### ✨ Form Experience
- **Two-column layout** (label + field) di desktop
- **Focus states** dengan blue glow effect
- **Hover states** untuk better interactivity
- **Error states** dengan red border dan background
- **Disabled states** dengan reduced opacity

### 📦 Card-Based Fieldsets
- White background dengan subtle shadow
- Gradient header dengan colored border
- Hover effect untuk depth
- Rounded corners (0.5rem)

### 🎯 Sticky Action Bar
- Always visible submit buttons
- Gradient background dengan blur effect
- Primary/Secondary button hierarchy
- Smooth transitions

### 📊 Modern Tables
- Sticky headers
- Hover row highlight
- Zebra striping (subtle)
- Responsive padding

### 💬 Enhanced Messages
- Color-coded alerts (success, error, warning, info)
- Icon indicators
- Slide-in animation
- Clear visual hierarchy

### 🎨 Inline Forms
- Clean table design
- Sticky headers
- Add button dengan gradient
- Delete button dengan hover effect

### ✅ Form Controls
- Larger checkboxes/radios (1.25rem)
- Custom focus states
- Smooth transitions
- Better touch targets

### 🔍 Enhanced Search & Filters
- Modern input styling
- Focus glow effect
- Hover states
- Clean sidebar filters

## Responsive Design

### Desktop (>1024px)
- Two-column form layout
- Full spacing
- All features enabled

### Tablet (768px - 1024px)
- Single column forms
- Reduced spacing
- Stacked buttons

### Mobile (<768px)
- Compact spacing
- Smaller fonts
- Full-width buttons
- Simplified layout

## Accessibility

### ✓ WCAG 2.1 Compliant
- Focus visible indicators
- Sufficient color contrast
- Keyboard navigation support
- Screen reader friendly
- Reduced motion support

### ✓ Touch-Friendly
- Minimum 44x44px touch targets
- Adequate spacing between elements
- Large buttons on mobile

## Dark Mode Support
- Automatic detection via `prefers-color-scheme`
- Inverted color palette
- Maintained contrast ratios
- Smooth transitions

## Performance

### Optimizations
- CSS variables untuk consistency
- Hardware-accelerated animations
- Minimal repaints/reflows
- Optimized selectors

### Loading States
- Form loading indicator
- Smooth page transitions
- Skeleton screens ready

## Browser Support
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Customization

### CSS Variables
Semua design tokens tersedia sebagai CSS variables di `:root`:
```css
--color-primary
--spacing-md
--border-radius-lg
--shadow-md
--transition-fast
```

### Override Example
```css
:root {
    --color-primary: #your-color;
    --border-radius-lg: 1rem;
}
```

## Components Styled

✅ Forms & Inputs
✅ Fieldsets (Card-based)
✅ Buttons (Primary, Secondary, Danger)
✅ Tables & Lists
✅ Inline Forms
✅ Messages & Alerts
✅ Breadcrumbs
✅ Pagination
✅ Filters
✅ Search Bar
✅ Checkboxes & Radios
✅ Select2 Dropdowns
✅ Readonly Fields
✅ Error States
✅ Loading States

## Best Practices

### DO ✓
- Use semantic HTML
- Follow spacing scale
- Maintain color consistency
- Test on multiple devices
- Consider accessibility

### DON'T ✗
- Override core styles unnecessarily
- Use inline styles
- Ignore responsive breakpoints
- Forget focus states
- Use too many colors

## Future Enhancements
- [ ] Custom date/time picker styling
- [ ] Enhanced file upload UI
- [ ] Drag & drop support
- [ ] Advanced animations
- [ ] Custom dashboard widgets

---

**Design Philosophy**: "Simplicity is the ultimate sophistication" - Leonardo da Vinci

Sistem ini dirancang untuk memberikan pengalaman yang **modern, professional, dan efisien** untuk staff apotek yang menggunakan sistem setiap hari.
