// Select required HTML elements
const tableBody = document.querySelector("#studentTable");
const statusMessage = document.querySelector("#status");


// --------------------------------------------------
// Function to display students in the table
// --------------------------------------------------

function displayStudents(students) {

    // Remove existing rows
    tableBody.replaceChildren();

    students.forEach(student => {

        const row = document.createElement("tr");

        [student.id, student.name, student.course].forEach(value => {

            const cell = document.createElement("td");

            // textContent safely inserts values as text
            cell.textContent = value;

            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}


// --------------------------------------------------
// Load JSON using jQuery AJAX
// --------------------------------------------------

$("#loadJson").on("click", function () {

    $("#status").text("Loading JSON data...");

    $.ajax({

        url: "students.json",

        method: "GET",

        dataType: "json",

        // Runs when JSON is successfully received
        success: function (data) {

            displayStudents(data.students);

            $("#status").text(
                "JSON data loaded using jQuery."
            );
        },

        // Runs when request fails
        error: function (xhr, status, error) {

            $("#status").text(
                `Request failed: ${error || status}`
            );
        }
    });
});


// --------------------------------------------------
// Load XML using Fetch API
// --------------------------------------------------

document
    .querySelector("#loadXml")
    .addEventListener("click", async () => {

        statusMessage.textContent =
            "Loading XML data...";

        try {

            // Fetch XML file
            const response =
                await fetch("students.xml");

            // Check HTTP status
            if (!response.ok) {

                throw new Error(
                    `HTTP error: ${response.status}`
                );
            }

            // Read XML response as text
            const xmlText =
                await response.text();


            // Convert XML text into an XML document
            const xmlDocument =
                new DOMParser().parseFromString(
                    xmlText,
                    "application/xml"
                );


            // Check whether XML is malformed
            if (
                xmlDocument.querySelector(
                    "parsererror"
                )
            ) {

                throw new Error(
                    "The XML document is invalid."
                );
            }


            // Extract student records
            const students = Array.from(

                xmlDocument.querySelectorAll(
                    "student"
                )

            ).map(student => ({

                id:
                    student.getAttribute("id"),

                name:
                    student
                        .querySelector("name")
                        .textContent,

                course:
                    student
                        .querySelector("course")
                        .textContent
            }));


            // Display students
            displayStudents(students);

            statusMessage.textContent =
                "XML data loaded successfully.";

        }

        catch (error) {

            statusMessage.textContent =
                `Error: ${error.message}`;
        }
    });