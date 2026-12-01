# Experiment 04: Responsive Web Pages with Bootstrap and Tailwind CSS

## Objective

To create the same responsive web page using two CSS frameworks — **Bootstrap** and **Tailwind CSS** — and understand their different approaches, responsive utilities, components, and design techniques.

## Technologies Used

- HTML5
- Bootstrap 5
- Tailwind CSS
- Bootstrap CDN
- Tailwind CSS CDN

## Project Structure

```text
Experiment-04/
│
├── bootstrap.html
├── tailwind.html
└── README.md
```

## Part A: Bootstrap

The `bootstrap.html` file implements the responsive webpage using **Bootstrap 5**.

### Features

- Bootstrap 5 CDN setup
- Responsive navigation bar
- Collapsible hamburger menu on smaller screens
- Responsive hero section
- Bootstrap 12-column grid system
- Responsive image using `img-fluid`
- Responsive service cards
- Bootstrap buttons and utility classes
- Responsive contact form
- Footer section

### Responsive Layout

Bootstrap grid classes are used to automatically change the layout according to screen size.

The hero section uses:

```html
col-lg-6
```

This creates two columns on larger screens and stacks the content on smaller screens.

The service cards use:

```html
col-md-6 col-lg-4
```

This provides:

- Mobile: 1 column
- Tablet: 2 columns
- Desktop: 3 columns

## Part B: Tailwind CSS

The `tailwind.html` file recreates the same responsive webpage using **Tailwind CSS utility classes**.

### Features

- Tailwind CSS CDN setup
- Responsive navigation bar
- Responsive hero section
- Flexbox-based responsive layout
- Responsive image
- Responsive service card grid
- Utility-based styling
- Hover effects
- Responsive contact form
- Footer section

### Responsive Layout

The hero section uses:

```html
flex flex-col lg:flex-row
```

This means the content is stacked vertically on smaller screens and displayed horizontally on larger screens.

The service section uses:

```html
grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3
```

This provides:

- Mobile: 1 column
- Tablet: 2 columns
- Desktop: 3 columns

## Contact Form

Both versions contain a responsive contact form with:

- Name field
- Email field
- Message field
- Submit button

The Bootstrap version uses classes such as:

```html
form-label
form-control
```

The Tailwind version uses utility classes such as:

```html
w-full border rounded px-3 py-2
```

## Bootstrap vs Tailwind CSS

| Feature | Bootstrap | Tailwind CSS |
|---|---|---|
| Approach | Component-based | Utility-first |
| Styling | Pre-built components | Utility classes |
| HTML | Shorter class names | More utility classes |
| Customization | Uses Bootstrap styles and overrides | Highly customizable |
| Learning | Easier for beginners | Requires learning utility classes |
| Best suited for | Quick prototypes and standard interfaces | Custom designs and modern interfaces |

## How to Run

1. Download or clone the project.
2. Open the project folder.
3. Open `bootstrap.html` in a web browser to view the Bootstrap version.
4. Open `tailwind.html` to view the Tailwind CSS version.
5. Resize the browser window or use browser Developer Tools to test responsiveness.

> An internet connection is required because Bootstrap and Tailwind CSS are loaded using CDN links.

## Result

The same responsive webpage was successfully created using **Bootstrap 5** and **Tailwind CSS**.

Both frameworks simplify responsive web development but follow different approaches. Bootstrap provides ready-made components and a responsive grid system, while Tailwind CSS provides utility classes that allow greater control over the design.