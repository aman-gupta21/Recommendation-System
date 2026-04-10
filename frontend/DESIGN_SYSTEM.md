# Design System & CSS Guide

## Color Palette

### Primary Colors
- **Primary**: `#2563eb` (Blue) - Main brand color
- **Primary Dark**: `#1e40af` (Dark Blue) - Hover states
- **Primary Light**: `#3b82f6` (Light Blue) - Backgrounds

### Secondary Colors
- **Success**: `#10b981` (Green) - Actions, confirmations
- **Danger**: `#ef4444` (Red) - Alerts, errors
- **Warning**: `#f59e0b` (Amber) - Warnings, cautions
- **Light Gray**: `#f9fafb` - Backgrounds
- **Border**: `#e5e7eb` - Dividers

### Text Colors
- **Primary**: `#1f2937` (Dark Gray) - Main text
- **Secondary**: `#6b7280` (Medium Gray) - Secondary text

## Typography

```css
/* Font Stack */
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
  'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue', sans-serif;

/* Font Weights */
.font-medium    /* 500 */
.font-semibold  /* 600 */
.font-bold      /* 700 */
```

## Spacing Scale

```
0.25rem = 4px    (.mt-1, .p-1)
0.5rem  = 8px    (.mt-2, .p-2)
0.75rem = 12px   (.mt-3, .p-3)
1rem    = 16px   (.mt-4, .p-4)
1.5rem  = 24px   (.mt-6, .p-6)
2rem    = 32px   (.mt-8, .p-8)
```

## Buttons

### Primary Button
```jsx
<button className="btn-primary">Submit</button>
```
- Gradient background (Primary → Primary Dark)
- White text
- Hover: Raised shadow, slight upward translation
- Disabled: 50% opacity

### Secondary Button
```jsx
<button className="btn-secondary">Confirm</button>
```
- Green background
- White text
- Hover: Darker green, raised shadow

### Outline Button
```jsx
<button className="btn-outline">Cancel</button>
```
- Transparent background with border
- Primary color text
- Hover: Filled with primary color

## Forms

### Input Field
```jsx
<input type="text" placeholder="Enter text" />
```
- 2px border (light gray)
- Rounded corners (0.5rem)
- Focus: Blue border + subtle shadow
- Padding: 0.75rem 1rem

### Label
```jsx
<label className="form-label">Email</label>
<input type="email" />
```

### Error Message
```jsx
<div className="form-error">This field is required</div>
```

## Cards

```jsx
<div className="card">
  <div className="card-body">
    {/* Content */}
  </div>
</div>
```

- White background
- Box shadow (medium)
- Hover: Lifted with larger shadow
- Border radius: 0.75rem

## Badges

```jsx
<span className="badge badge-primary">New</span>
<span className="badge badge-success">Active</span>
<span className="badge badge-warning">Pending</span>
<span className="badge badge-danger">Alert</span>
```

- Rounded pill shape
- Colored background with matching text
- Font size: 0.875rem
- Padding: 0.25rem 0.75rem

## Alerts

```jsx
<div className="alert alert-success">Success message</div>
<div className="alert alert-error">Error message</div>
<div className="alert alert-warning">Warning message</div>
<div className="alert alert-info">Info message</div>
```

- Left border (4px colored)
- Animated slide-in from top
- Padding: 1rem 1.25rem

## Animations

### Available Animations
- `fade-in` - Fade in effect
- `slide-in-up` - Slide up from bottom
- `slide-in-down` - Slide down from top
- `slide-in-left` - Slide in from left
- `slide-in-right` - Slide in from right

### Timing
- Fast: 150ms
- Base: 250ms
- Slow: 350ms

```jsx
<div className="fade-in">Fades in</div>
<div className="slide-in-up">Slides up</div>
```

## Utility Classes

### Text Utilities
```jsx
<p className="text-center">Centered text</p>
<p className="text-right">Right aligned</p>
<p className="text-left">Left aligned</p>
<p className="text-muted">Secondary text</p>
<p className="text-primary">Blue text</p>
<p className="text-success">Green text</p>
<p className="text-danger">Red text</p>
```

### Opacity
```jsx
<div className="opacity-50">50% opacity</div>
<div className="opacity-75">75% opacity</div>
```

### Line Clamping
```jsx
<h3 className="line-clamp-1">Single line...</h3>
<h3 className="line-clamp-2">Two lines max...</h3>
<h3 className="line-clamp-3">Three lines max...</h3>
```

## Responsive Design

### Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1023px
- Desktop: ≥ 1024px

### Responsive Classes
```jsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4">
  {/* 1 column on mobile, 2 on tablet, 4 on desktop */}
</div>

<div className="hide-mobile">Desktop only</div>
<div className="show-mobile">Mobile only</div>
```

## Shadows

```css
--shadow-sm:  0 1px 2px 0 rgba(0, 0, 0, 0.05);
--shadow-md:  0 4px 6px -1px rgba(0, 0, 0, 0.1);
--shadow-lg:  0 10px 15px -3px rgba(0, 0, 0, 0.1);
--shadow-xl:  0 20px 25px -5px rgba(0, 0, 0, 0.1);
```

## Components

### Navigation
- Sticky top (z-index: 1000)
- Gradient background
- Smooth transitions

### Product Cards
- Hover: Image zoom + shadow increase + transform up
- Website badge top-right
- Price highlighted in blue
- Two action buttons: Cart + Buy

### Search Results
- Product image on left
- Details on right (responsive)
- Price comparison grid (4-5 columns on desktop)
- Color-coded website badges
- Direct "Buy" buttons

### Forms
```jsx
<div className="form-group">
  <label className="form-label">Email</label>
  <input type="email" />
  <div className="form-helper">Enter your email address</div>
  <div className="form-error">Invalid email</div>
</div>
```

## Transitions

All interactive elements use smooth transitions:
- Buttons: 150ms
- Cards: 250ms
- Modals: 350ms

## Accessibility

- Focus states on all interactive elements
- Color contrast ratios ≥ 4.5:1
- Screen reader friendly classes (`.sr-only`)
- Keyboard navigable
- Semantic HTML

## Browser Support

- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- IE11: Partial (no CSS Grid, no CSS Variables)

## Best Practices

1. **Use Semantic HTML First**
   ```jsx
   <button>Action</button>  // Good
   <div onClick={}>Action</div>  // Bad
   ```

2. **Color Meaning**
   - Blue: Primary action
   - Green: Success/Confirm
   - Red: Danger/Error
   - Amber: Warning

3. **Spacing**
   - Use spacing scale consistently
   - Don't create new sizes
   - Use gaps for component spacing

4. **Typography**
   - Base size: 16px (1rem)
   - Line height: 1.6
   - Max line length: 65-75 characters

5. **Animations**
   - Keep animations short (150-350ms)
   - Only animate on state changes
   - Don't animate on scroll

## Examples

### Button with Icon
```jsx
<button className="btn-primary">
  <FaDownload /> Download
</button>
```

### Card with Content
```jsx
<div className="card fade-in">
  <div className="card-header">
    <h2 className="font-bold">Title</h2>
  </div>
  <div className="card-body">
    Content here
  </div>
  <div className="card-footer">
    Footer actions
  </div>
</div>
```

### Alert
```jsx
<div className="alert alert-success slide-in-down">
  <strong>Success!</strong> Your action was completed.
</div>
```

### Product Grid
```jsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
  {products.map(product => (
    <div key={product.id} className="card">
      {/* Card content */}
    </div>
  ))}
</div>
```

## CSS Variables Reference

Access all CSS variables defined in `:root`:
```css
var(--primary-color)
var(--primary-dark)
var(--secondary-color)
var(--danger-color)
var(--warning-color)
var(--shadow-lg)
var(--transition-base)
/* etc. */
```
