from django.shortcuts import render
from .models import Categories

def index(request):
    #select * from categories
    categories = Categories.objects.all()
    return render(request, 'category/index.html', {'categories': categories})

def CategoryCreate(request):
    if request.method == 'POST':
        # Handle form submission and save the category
        title = request.POST.get('title')
        
        # Save the category to the database using ORM
        #insert into categories(title, status) values(title, true)
        Categories.objects.create(title=title, status=True)
        #redirect to the index page after successful creation
        return render(request, 'category/index.html', {'message': 'Category created successfully!'})
    
    return render(request, 'category/create.html')

def CategoryEdit(request, id):

    #find the category by id from the database 
    category = Categories.objects.get(id=id)
    
    if request.method == 'POST':
        # Handle form submission and update the category
        title = request.POST.get('title')
        status = request.POST.get('status')
        
        # Update the category in the database using ORM
        category.title = title
        category.status = status
        category.save()
        
        # Redirect to the index page after successful update
        return render(request, 'category/index.html', {'message': 'Category updated successfully!'})
    
    return render(request, 'category/edit.html', {'category': category})

def CategoryDelete(request, id):
    category = Categories.objects.get(id=id)
    
    if request.method == 'POST':
        # Handle form submission and delete the category
        category.delete()
        
        # Redirect to the index page after successful deletion
        return render(request, 'category/index.html', {'message': 'Category deleted successfully!'})
    
    return render(request, 'category/delete.html', {'cat': category})