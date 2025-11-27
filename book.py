class Book:
    
    # Dictionary that links each genre to it's respective number
    __GENRE_DICT = {
        0:"Romance", 
        1:"Mystery", 
        2:"Science Fiction", 
        3:"Thriller", 
        4:"Young Adult",
        5:"Children's Fiction", 
        6:"Self-help", 
        7:"Fantasy", 
        8:"Historical Fiction", 
        9:"Poetry"
        }
    
    def __init__(self, isbn, title, author, genre, available):
        self.__isbn = isbn
        self.__title = title
        self.__author = author
        self.__genre = int(genre)
        self.__available = available
    
    def get_isbn(self):
        return self.__isbn
    
    def get_title(self):
        return self.__title
    
    def get_author(self):
        return self.__author
    
    def get_genre_num(self):
        return self.__genre
    
    def get_genre_name(self):
        return Book.__GENRE_DICT.get(self.__genre)
    
    def get_availability(self):
        if(self.__available == "True"):
            availability = "Available"
        else:
            availability = "Borrowed"
        return availability
    
    def get_availability_bool(self):
        if(self.__available == "True"):
            return True
        else:
            return False
    
    def set_title(self, title):
        self.__title = title
    
    def set_author(self, author):
        self.__author = author
    
    def set_isbn(self, isbn):
        self.__isbn = isbn
    
    def set_genre(self, genre):
        self.__genre = genre
    
    def borrow_it(self):
        self.__available = "False"
    
    def return_it(self):
        self.__available = "True"
    
    def __str__(self):
        return f"{self.__isbn:14s} {self.__title:25s} {self.__author:25s} {self.get_genre_name():20s} {self.get_availability():s}"