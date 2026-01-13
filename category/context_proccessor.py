from .models import Category



def menu_links(request):
    # feting all categories from database
    links = Category.objects.all()
    x = dict(links=links)
    # {'links': <QuerySet [<Category: Shirts>, <Category: jeans>, <Category: T shirt>, <Category: Jackets>, <Category: Shoes>]>}
    print(x)
    return dict(links=links)