# Experiment 03: Responsive Web Page with HTML and CSS

## Objective

To create a responsive web page using HTML5 and CSS3 that automatically adjusts its layout according to different screen sizes using Flexbox, CSS Grid, and Media Queries.

## Features

- Responsive navigation bar
- Header section
- Responsive card layout
- CSS Grid for arranging cards
- Media Queries for different screen sizes
- Responsive image
- Dark mode support
- Footer section
- No external CSS framework used

## Technologies Used

- HTML5
- CSS3
- Flexbox
- CSS Grid
- Media Queries

## Responsive Breakpoints

The webpage changes its layout according to the screen size:

- **Phone (≤ 480px):** Single-column layout
- **Tablet (≤ 768px):** Two-column layout
- **Desktop:** Three-column layout
- **Large Desktop (> 1024px):** Four-column layout

## Project Structure

```text
Experiment-03/
│
├── index.html
├── image.jpg
└── README.md
```

> `image.jpg` is required only when using a local image for the responsive image section.

## How to Run

1. Download or clone the project.
2. Open the project folder.
3. Open `index.html` in any modern web browser.
4. Resize the browser window to observe the responsive layout.
5. Chrome DevTools can also be used to test different device screen sizes.

## Responsive Design

The project uses CSS Media Queries to modify the layout for different devices. CSS Grid is used for the card layout, while Flexbox is used in components such as the navigation bar.

The responsive image uses:

```css
max-width: 100%;
height: auto;
```

This allows the image to scale according to the available space without losing its aspect ratio.

## Dark Mode

The webpage supports the user's system dark-mode preference using:

```css
@media (prefers-color-scheme: dark)
```

When dark mode is enabled on the device, the background and text colors of the webpage automatically change.

## Result

A responsive webpage was successfully created using HTML5 and CSS3. The page adapts to phone, tablet, desktop, and large desktop screen sizes without using any external CSS framework.