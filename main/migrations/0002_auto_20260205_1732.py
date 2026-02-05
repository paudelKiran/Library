from django.db import migrations


def add_sample_books(apps, schema_editor):
    Book = apps.get_model('main', 'Book')
    
    sample_books = [
        {
            'title': 'To Kill a Mockingbird',
            'author': 'Harper Lee',
            'isbn': '9780061120084',
            'description': 'A classic novel about racial injustice and childhood innocence in the American South.',
        },
        {
            'title': '1984',
            'author': 'George Orwell',
            'isbn': '9780452284234',
            'description': 'A dystopian social science fiction novel about totalitarianism and surveillance.',
        },
        {
            'title': 'Pride and Prejudice',
            'author': 'Jane Austen',
            'isbn': '9780141439518',
            'description': 'A romantic novel about manners, upbringing, and marriage in Georgian England.',
        },
        {
            'title': 'The Great Gatsby',
            'author': 'F. Scott Fitzgerald',
            'isbn': '9780525478515',
            'description': 'A story of Jay Gatsby and his pursuit of the American Dream in the Jazz Age.',
        },
        {
            'title': 'Harry Potter and the Philosopher\'s Stone',
            'author': 'J.K. Rowling',
            'isbn': '9780747532699',
            'description': 'The first book in the Harry Potter series about a young wizard\'s adventures.',
        },
        {
            'title': 'The Catcher in the Rye',
            'author': 'J.D. Salinger',
            'isbn': '9780316769174',
            'description': 'A coming-of-age story told through the eyes of teenager Holden Caulfield.',
        },
        {
            'title': 'Lord of the Flies',
            'author': 'William Golding',
            'isbn': '9780571056866',
            'description': 'A story about a group of boys stranded on an uninhabited island.',
        },
        {
            'title': 'The Hobbit',
            'author': 'J.R.R. Tolkien',
            'isbn': '9780547928227',
            'description': 'A fantasy adventure about Bilbo Baggins and his journey to the Lonely Mountain.',
        },
        {
            'title': 'Rich Dad Poor Dad',
            'author': 'Robert Kiyosaki',
            'isbn': '9780446677479',
            'description': 'A guide to financial education and building wealth through investment and real estate.',
        },
        {
            'title': 'The Intelligent Investor',
            'author': 'Benjamin Graham',
            'isbn': '9780060555665',
            'description': 'The classic guide to value investing and financial wisdom.',
        },
        {
            'title': 'Think and Grow Rich',
            'author': 'Napoleon Hill',
            'isbn': '9781585424337',
            'description': 'A personal development and self-help book on achieving financial success.',
        },
        {
            'title': 'The Millionaire Next Door',
            'author': 'Thomas Stanley',
            'isbn': '9781589795471',
            'description': 'A study of wealth-building habits and characteristics of millionaires.',
        },
        {
            'title': 'A Random Walk Down Wall Street',
            'author': 'Burton Malkiel',
            'isbn': '9780393330335',
            'description': 'A comprehensive guide to investment theory and portfolio management.',
        },
        {
            'title': 'The Total Money Makeover',
            'author': 'Dave Ramsey',
            'isbn': '9781595555274',
            'description': 'A step-by-step plan for financial fitness and debt elimination.',
        },
    ]
    
    for book_data in sample_books:
        if not Book.objects.filter(isbn=book_data['isbn']).exists():
            Book.objects.create(**book_data)


def reverse_sample_books(apps, schema_editor):
    Book = apps.get_model('main', 'Book')
    sample_isbns = [
        '9780061120084', '9780452284234', '9780141439518', '9780525478515',
        '9780747532699', '9780316769174', '9780571056866', '9780547928227',
        '9780446677479', '9780060555665', '9781585424337', '9781589795471',
        '9780393330335', '9781595555274'
    ]
    Book.objects.filter(isbn__in=sample_isbns).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("main", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_sample_books, reverse_sample_books),
    ]
