from . import db

class Library(db.model):
    _tablename_ = 'library'

    isbn = db.column(db.String(13), primary_key=True)
    title = db.column(db.String(255), nullable=False)
    author = db.column(db.String(255), nullable=False)
    
    def to_dict(self):
        return{
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author
        }