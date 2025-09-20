from models import Library, db

class LibraryRepository:

    @staticmethod
    def find_all(self):
        return Library.query.all()
    
    @staticmethod
    def find_by_id(self, isbn):
        return Library.query.get(isbn=isbn).first()
    
    @staticmethod
    def save(self, library):
        db.session.add(book)
        db.session.commit()
        return book
    
    @staticmethod
    def update(self, book):
        book = Library.query.get(isbn=isbn)
        if not book:
            return None
        for key, value in book:
            if hasattr(book, key):
               setattr(book, key, value)
        db.session.commit()
        return book
    
    @staticmethod
    def delete(self, isbn):
        book = Library.query.get(isbn=isbn)
        if not book:
            return None
        
        db.session.delete(book)
        db.session.commit()
        return book
