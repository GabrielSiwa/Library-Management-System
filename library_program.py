import os
import book

def load_books(file_path, book_list):
    """Loads books from a CSV file and appends them to the given list of Book objects."""
    # Open CSV file for reading
    bookFile = open(file_path, 'r')
    # Counter for books loaded
    num_books_loaded = 0
    
    # Loops through each line in the file
    for line in bookFile:
        # Split line to components via comma delimiter
        info = line.rstrip().split(',')
        # Create book object with info from line and append to book list
        book_list.append(book.Book(info[0], info[1], info[2], info[3], info[4]))
        # Increment counter per book loaded
        num_books_loaded += 1
    # Close the file
    bookFile.close()

    # Return number of books loaded
    return num_books_loaded

def print_menu(heading, menu_options):
    """Display menu with heading and options, and prompt the user for selection."""
    # Initialize a list to store valid options, add admin code as a string.
    validOptions = ['2130']
    # Add the menu options to the list as valid options
    for key in menu_options.keys():
        validOptions.append(str(key))
    
    # Print menu heading
    print(f"\n{heading}")
    print("=" * len(heading)) 
    # Iterate over menu options and print each option number and description
    for option_num, option_desc in menu_options.items():
        print(f"{option_num}. {option_desc}")

    # Prompt user for selection
    user_input = input("Enter your selection: ")
    # Validate user input against the list of valid options
    while user_input not in validOptions:
        # If input not valid, inform user and re-prompt
        print("Invalid option")
        user_input = input("Enter your selection: ")
    # Return user's valid input
    return int(user_input)
  
def search_books(book_list,search_string):
    '''Searches the book list for a given search string and returns a list of books that contain the search string in the isbn, title, author, or genre fields.'''
    # Create an empty list to store the search results
    search_results = []
    search_string = search_string.lower().strip()
    # Iterate over each book in the book list
    for book in book_list:
        if (search_string in book.get_isbn().lower()
            or search_string in book.get_title().lower()
            or search_string in book.get_author().lower()
            or search_string in book.get_genre_name().lower()):
                search_results.append(book)
    # Return the search results list
    return search_results

def borrow_book(book_list):
    '''This function allows the user to borrow a book from the library.'''
    # Get the ISBN of the book the user wants to borrow
    user_isbn = input("Enter the ISBN of the book you want to borrow: ")
    # Find the book in the list by passing it to the function find_book_by_isbn
    index = find_book_by_isbn(book_list, user_isbn)
    # If the book is not found, print "Book not found."
    if index == -1:
        print("No book found with that ISBN.")
    # If the book is found and its available, call the borrow_it method on the book
    elif book_list[index].get_availability() == "Available":
        book_list[index].borrow_it()
        print(f"'{book_list[index].get_title()}' with ISBN {user_isbn} successfully borrowed.")
    # print a message saying that the book is not currently available
    else:
        print(f"'{book_list[index].get_title()}' with ISBN {user_isbn} is not currently available.")

def find_book_by_isbn(books, isbn):
    '''Search through the list of books and gets the ISBN of each book then return index if found or -1 otherwise'''
    # creates a variable for index to keep track of the current index in the list
    index = 0
    # check if ISBN of the current book matches the ISBN parameter 
    for book in books:
        # if a match of ISBN is found, return index
        if book.get_isbn() == isbn:
            return index
        index += 1
    return -1

def return_book(book_list):
    ''' This function allows the user to return a book to the library. '''
    # Get the ISBN of the book the user wants to return
    user_isbn = input("Enter the 13-digit ISBN (format 999-9999999999): ")
    # Find the book in the list by passing it to the function find_book_by_isbn
    # This function returns the index of the book in the list, or -1 if the book is not found
    index = find_book_by_isbn(book_list, user_isbn)
    # If the book is not found (index is -1), print "No book found with that ISBN."
    if index == -1:
        print("No book found with that ISBN.")
    # If the book is found (index is not -1) and it's borrowed (availability is "Borrowed"),
    # call the return_it method on the book to mark it as returned
    elif book_list[index].get_availability() == "Borrowed":
        book_list[index].return_it()
        # Print a success message with the title of the book and its ISBN
        print(f"'{book_list[index].get_title()}' with ISBN {user_isbn} successfully returned.")
    # If the book is found but it's not borrowed (availability is not "Borrowed"),
    # print a message saying that the book is not currently borrowed
    else:
        print(f"'{book_list[index].get_title()}' with ISBN {user_isbn} is not currently borrowed.")
        
def add_book(books):
    '''This function allows you to add a new book to the library'''
    # Prompt the user to enter ISBN, Title, Author, and Genre
    isbn = input("Enter the ISBN: ")
    title = input("Enter the title: ")
    author = input("Enter the author: ")
    genre = input("Enter the genre name: ")
    # Check if the entered genre is valid 
    while genre not in book.Book._Book__GENRE_DICT.values():
        # if genre is not valid, inform user to prompt them to enter the genre again
        print("Invalid genre. Choices are: Romance, Mystery, Science Fiction, Thriller, Young Adult, Children's Fiction, Self-help, Fantasy, Historical Fiction, Poetry")
        genre = input("Enter the genre name: ")
    # Convert the genre name to its corresponding number using the genre dictionary
    genre_list = list(book.Book._Book__GENRE_DICT.values()).index(genre)
    # Set the availability of the book to True, indicating it is available for borrowing
    available = "True"
    # Create a new Book object with the entered details and add it to the list of books
    books.append(book.Book(isbn, title, author, genre_list, available))
    print(f"'{title}' with ISBN {isbn} successfully added.")

def remove_book(books):
    '''Allows the user to remove a book from the library.'''
    # Prompt the user to enter the ISBN
    isbn = input("Enter the ISBN of the book to remove: ")
    # Find the index of the book in the list using its ISBN
    index = find_book_by_isbn(books, isbn)
    # Check if the book was found in the list
    if index != -1:
        # If found, remove the book from the list\
        print(f"'{books[index].get_title()}' with ISBN {books[index].get_isbn()} successfully removed.")
        books.pop(index)
    else:
        # if book not found, inform user
        print("Book not found.")

def save_books(book_list, filePath):
    """Saves the books and their info from the list to a CSV file."""
    # Initialize a counter for the number of books saved
    num_books_saved = 0
    # Open the CSV file in write mode
    bookFile = open(filePath, "w")
    # Iterate over each book in book list
    for book in book_list:
        # Prepare the book isbn, title, author, genre (number), and availability as a comma-separated string
        book_data = ",".join([
            book.get_isbn(),
            book.get_title(),
            book.get_author(),
            str(book.get_genre_num()),
            str(book.get_availability_bool())
        ])
        # Write the book info to the file, end with newline character
        bookFile.write(book_data + '\n')
        # Increment counter per book saved
        num_books_saved += 1
    # Close the file after writing all book details
    bookFile.close()
    # Return the number of books saved
    return num_books_saved

def print_books(books_list):
    print("\n-- Print book catalog --", 
          f"\n{"ISBN":14s} {"Title":25s} {"Author":25s} {"Genre":20s} {"Availability":s}",
          f"\n{"-" * 14} {"-" * 25} {"-" * 25} {"-" * 20} {"-" * 12}", sep="")
    for book in books_list:
        print(book.__str__())

def main():
    print("Starting the system ...")
    filePath = input("Enter book catalog filename: ")
    while not os.path.exists(filePath):
        filePath = input("File not found. Re-enter book catalog filename: ")
    book_list = []
    load_books(filePath, book_list)
    print("Book catalog has been loaded")
    
    MENU_HEADER = "Reader's Guild Library - Main Menu"
    ADMIN_HEADER = "Reader's Guild Library - Librarian Menu"
    ADMIN_CODE = 2130
    
    '''Dictionary with both the main menu options and one with the admin options menu'''
    OPTIONS = {1:"Search for books", 2:"Borrow a book", 3:"Return a book", 0:"Exit the system"}
    ADMIN_OPTIONS = {1:"Search for books", 2:"Borrow a book", 3:"Return a book", 4:"Add a book", 5:"Remove a book", 6:"Print catalog", 0:"Exit the system"}
    
    '''This boolean checks if the admin passcode was inputed, it will use this to determine which menu to print'''
    admin_bool = False
    
    userInput = ""
    while userInput != 0:
        if admin_bool == True:
            userInput = print_menu(ADMIN_HEADER, ADMIN_OPTIONS)
        else: 
            userInput = print_menu(MENU_HEADER, OPTIONS)
        
        if userInput == ADMIN_CODE:
            admin_bool = True
        
        match userInput:
            case 1:
                print("\n-- Search for books --")
                searchStr = input("Enter search value: ")
                tempList = search_books(book_list, searchStr)
                if len(tempList) == 0:
                    print("No matching books found.")
                else:
                    print_books(tempList)
        
            case 2:
                print("\n-- Borrow a book --")
                borrow_book(book_list)
                
            case 3:
                print("\n-- Return a book --")
                return_book(book_list)
                
            case 4:
                print("\n-- Add a book --")
                add_book(book_list)
                
            case 5:
                print("\n-- Remove a book --")
                remove_book(book_list)
                
            case 6:
                print("\n-- Print book catalog --")
                print_books(book_list)
                
            case 0:
                print("\n-- Exit the system --")
                save_books(book_list, filePath)
                print("Book catalog has been saved.\n",
                      "Good Bye!", sep="")
            
if __name__ == "__main__":
    main()