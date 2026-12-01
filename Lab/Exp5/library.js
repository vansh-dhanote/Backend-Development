// Lab Experiment 05
// PBL Activity - Library Book Management


// 1. Define an array named library
const library = [];


// 2. Function to add a new book
function addBook(title, author) {

    const book = {
        title: title,
        author: author
    };

    library.push(book);

    console.log(`Book added: ${title}`);
}


// 3. Function to find a book by title
function findBook(title) {

    const book = library.find(
        book => book.title.toLowerCase() === title.toLowerCase()
    );

    if (book) {
        return book;
    } else {
        return "Book not found";
    }
}


// 4. Testing the functions

console.log("--- Library Management System ---");

addBook("The Alchemist", "Paulo Coelho");
addBook("Atomic Habits", "James Clear");
addBook("Clean Code", "Robert C. Martin");

console.log("\nLibrary Books:");
console.log(library);

console.log("\nSearching for Atomic Habits:");
console.log(findBook("Atomic Habits"));

console.log("\nSearching for Harry Potter:");
console.log(findBook("Harry Potter"));