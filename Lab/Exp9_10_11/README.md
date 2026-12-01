# Experiments 9, 10 and 11

## Asynchronous Data Exchange and Interactive Web Development

This combined experiment demonstrates asynchronous data exchange and interactive web development using AJAX, XML, JSON, jQuery, HTML, CSS and JavaScript.

## Features

- Load student data asynchronously without reloading the webpage.
- Retrieve JSON data using jQuery AJAX.
- Retrieve XML data using the Fetch API.
- Parse XML data using `DOMParser`.
- Display student records dynamically in an HTML table.
- Handle HTTP and data-loading errors.
- Update webpage content dynamically using JavaScript and jQuery.

## Technologies Used

- HTML5
- CSS3
- JavaScript
- AJAX
- Fetch API
- JSON
- XML
- jQuery

## Project Structure

```text
Experiment09_11/
│
├── index.html
├── style.css
├── app.js
├── students.json
├── students.xml
└── README.md
```

## How to Run

1. Open the project folder in Visual Studio Code.
2. Install the **Live Server** extension if it is not already installed.
3. Right-click `index.html`.
4. Select **Open with Live Server**.
5. Click **Load JSON Students** to retrieve data using jQuery AJAX.
6. Click **Load XML Students** to retrieve and process XML data.

> Do not open `index.html` directly using the `file://` protocol because browsers may block local AJAX requests.

## Expected Output

The application displays three student records in a table after loading either the JSON or XML data.

Both operations update the webpage asynchronously without performing a full-page reload.

## Conclusion

This experiment demonstrates asynchronous communication using AJAX, JSON and XML. It also shows how jQuery AJAX, the Fetch API and DOM manipulation can be used to dynamically retrieve and display data in a web application.