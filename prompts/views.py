from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q, Count
from .models import Prompt, Category, Tag
from .forms import PromptForm,CategoryForm, TagForm
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa

def dashboard(request):
    total_prompts = Prompt.objects.count()
    total_categories = Category.objects.count()
    total_tags = Tag.objects.count()
    total_favorites = Prompt.objects.filter(favorite=True).count()

    context = {
        'total_prompts': total_prompts,
        'total_categories': total_categories,
        'total_tags': total_tags,
        'total_favorites': total_favorites,
    }
    return render(request, 'prompts/dashboard.html',context)

def profile(request):
    return render(request, 'prompts/profile.html')

def my_prompts_view(request):
    prompts = Prompt.objects.all()
    categories = Category.objects.all()

    search_query = request.GET.get('search')
    category_filter = request.GET.get('category')
    sort_option = request.GET.get('sort')

    if search_query:
        prompts = prompts.filter(
            Q(title__icontains=search_query) |
            Q(prompt_text__icontains=search_query) |
            Q(tags__icontains=search_query) |
            Q(category__icontains=search_query)
        )

    if category_filter:
        prompts = prompts.filter(category_name=category_filter)

    if sort_option:
        if sort_option == 'newest':
            prompts = prompts.order_by('-created_at')
        elif sort_option == 'oldest':
            prompts = prompts.order_by('created_at')
        elif sort_option == 'title':
            prompts = prompts.order_by('title')
        elif sort_option == 'category':
            prompts = prompts.order_by('category')

    context = {
        'prompts': prompts,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
        'sort_option': sort_option
    }
    return render(request, 'prompts/prompts.html', context)


def categories_view(request):
    # Count prompts per category
    categories = Category.objects.annotate(prompt_count=Count('prompts'))
    context = {'categories':categories}
    return render(request, 'prompts/category.html',context)

def tags_view(request):
    # Count prompts per tag
    tags = Tag.objects.annotate(prompt_count=Count('prompts'))
    context = {'tags':tags}
    return render(request, 'prompts/tags.html',context)

def favorites_view(request):
    favorite_prompts = Prompt.objects.filter(favorite=True).order_by('-created_at')
    return render(request, 'prompts/favourites.html', {'favorite_prompts': favorite_prompts})

def analytics_view(request):
    return render(request, 'prompts/analytics.html')


def create_prompt(request):
    if request.method == 'POST':
        form = PromptForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('my_prompts')
    else:
        form = PromptForm()
    return render(request, 'prompts/prompt_form.html', {'form': form, 'mode': 'Create'})

def edit_prompt(request, pk):
    prompt = get_object_or_404(Prompt, id=pk)
    if request.method == 'POST':
        form = PromptForm(request.POST, instance=prompt)
        if form.is_valid():
            form.save()
            return redirect('my_prompts')
    else:
        form = PromptForm(instance=prompt)
    return render(request, 'prompts/prompt_form.html', {'form': form, 'prompt': prompt, 'mode': 'Edit'})

def delete_prompt(request, pk):
    prompt = get_object_or_404(Prompt, pk=pk)
    if request.method == 'POST':
        prompt.delete()
        return redirect('my_prompts')
    return render(request, 'prompts/delete_confirm.html', {
        'item_type': 'Prompt',
        'object_name': prompt.title,
        'description': prompt.prompt_text
    })

def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        return redirect('categories')
    return render(request, 'prompts/delete_confirm.html', {
        'item_type': 'Category',
        'object_name': category.name
    })

def delete_tag(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    if request.method == 'POST':
        tag.delete()
        return redirect('tags')
    return render(request, 'prompts/delete_confirm.html', {
        'item_type': 'Tag',
        'object_name': tag.name
    })



def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categories')  # or wherever you want
    else:
        form = CategoryForm()
    return render(request, 'prompts/create_category_tag.html', {'form': form, 'item_type': 'Category'})

def create_tag(request):
    if request.method == 'POST':
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tags')  # or wherever you want
    else:
        form = TagForm()
    return render(request, 'prompts/create_category_tag.html', {'form': form, 'item_type': 'Tag'})




from django.utils import timezone

def export_pdf(request):
    prompts = Prompt.objects.all().order_by('-created_at')
    categories = Category.objects.all()
    tags = Tag.objects.all()
    favorites = Prompt.objects.filter(favorite=True)

    template_path = 'prompts/pdf_export.html'
    context = {
        'prompts': prompts,
        'categories': categories,
        'tags': tags,
        'favorites': favorites,
        'now': timezone.now(),
    }

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="prompt_data_export.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    # Create PDF
    pisa_status = pisa.CreatePDF(html, dest=response)

    # Check if error occurred
    if pisa_status.err:
        return HttpResponse('We had errors while generating the PDF document')

    return response


def toggle_favorite(request, pk):
    prompt = get_object_or_404(Prompt, id=pk)
    prompt.favorite = not prompt.favorite
    prompt.save()
    # Redirect back to the same page the user was on
    return redirect(request.META.get('HTTP_REFERER', 'my_prompts'))

# def toggle_favorite(request, pk):
#     prompt = get_object_or_404(Prompt, pk=pk)
#     prompt.favorite = not prompt.favorite
#     prompt.save()
#     return redirect('dashboard')


























# from django.shortcuts import render, get_object_or_404, redirect
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from django.http import JsonResponse, HttpResponse
# from django.db.models import Q, Count
# from django.core.paginator import Paginator
# from .models import Prompt, Category, Tag
# from .forms import PromptForm, CategoryForm, TagForm, SearchForm
# import json

# @login_required
# def dashboard(request):
#     total_prompts = Prompt.objects.filter(user=request.user).count()
#     total_categories = Category.objects.count()
#     total_tags = Tag.objects.count()
#     recent_prompts = Prompt.objects.filter(user=request.user)[:5]
    
#     context = {
#         'total_prompts': total_prompts,
#         'total_categories': total_categories,
#         'total_tags': total_tags,
#         'recent_prompts': recent_prompts,
#     }
#     return render(request, 'prompts/dashboard.html', context)

# @login_required
# def prompt_list(request):
#     prompts = Prompt.objects.filter(user=request.user, is_active=True)
    
#     # Handle search
#     search_form = SearchForm(request.GET)
#     if search_form.is_valid():
#         query = search_form.cleaned_data.get('query')
#         category = search_form.cleaned_data.get('category')
        
#         if query:
#             prompts = prompts.filter(
#                 Q(title__icontains=query) | 
#                 Q(description__icontains=query) | 
#                 Q(content__icontains=query)
#             )
        
#         if category:
#             prompts = prompts.filter(category=category)
    
#     # Pagination
#     paginator = Paginator(prompts, 12)  # 12 prompts per page
#     page_number = request.GET.get('page')
#     page_obj = paginator.get_page(page_number)
    
#     context = {
#         'page_obj': page_obj,
#         'search_form': search_form,
#     }
#     return render(request, 'prompts/prompt_list.html', context)

# @login_required
# def prompt_detail(request, pk):
#     prompt = get_object_or_404(Prompt, pk=pk, user=request.user)
#     return render(request, 'prompts/prompt_detail.html', {'prompt': prompt})

# @login_required
# def prompt_create(request):
#     if request.method == 'POST':
#         form = PromptForm(request.POST)
#         if form.is_valid():
#             prompt = form.save(commit=False)
#             prompt.user = request.user
#             prompt.save()
#             form.save_m2m()  # Save many-to-many relationships
#             messages.success(request, 'Prompt created successfully!')
#             return redirect('prompts:prompt_detail', pk=prompt.pk)
#     else:
#         form = PromptForm()
    
#     return render(request, 'prompts/prompt_form.html', {'form': form, 'title': 'Create New Prompt'})

# @login_required
# def prompt_edit(request, pk):
#     prompt = get_object_or_404(Prompt, pk=pk, user=request.user)
    
#     if request.method == 'POST':
#         form = PromptForm(request.POST, instance=prompt)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Prompt updated successfully!')
#             return redirect('prompts:prompt_detail', pk=prompt.pk)
#     else:
#         form = PromptForm(instance=prompt)
    
#     return render(request, 'prompts/prompt_form.html', {'form': form, 'title': 'Edit Prompt', 'prompt': prompt})

# @login_required
# def prompt_delete(request, pk):
#     prompt = get_object_or_404(Prompt, pk=pk, user=request.user)
    
#     if request.method == 'POST':
#         prompt.delete()
#         messages.success(request, 'Prompt deleted successfully!')
#         return redirect('prompts:prompt_list')
    
#     return render(request, 'prompts/prompt_confirm_delete.html', {'prompt': prompt})

# @login_required
# def category_list(request):
#     categories = Category.objects.annotate(prompt_count=Count('prompts')).order_by('name')
#     return render(request, 'prompts/category_list.html', {'categories': categories})

# @login_required
# def category_create(request):
#     if request.method == 'POST':
#         form = CategoryForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Category created successfully!')
#             return redirect('prompts:category_list')
#     else:
#         form = CategoryForm()
    
#     return render(request, 'prompts/category_form.html', {'form': form, 'title': 'Create Category'})

# @login_required
# def category_edit(request, pk):
#     category = get_object_or_404(Category, pk=pk)
    
#     if request.method == 'POST':
#         form = CategoryForm(request.POST, instance=category)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Category updated successfully!')
#             return redirect('prompts:category_list')
#     else:
#         form = CategoryForm(instance=category)
    
#     return render(request, 'prompts/category_form.html', {'form': form, 'title': 'Edit Category', 'category': category})

# @login_required
# def category_delete(request, pk):
#     category = get_object_or_404(Category, pk=pk)
    
#     if request.method == 'POST':
#         category.delete()
#         messages.success(request, 'Category deleted successfully!')
#         return redirect('prompts:category_list')
    
#     return render(request, 'prompts/category_confirm_delete.html', {'category': category})

# # Similar functions for tags (tag_list, tag_create, tag_edit, tag_delete)

# @login_required
# def search_prompts(request):
#     query = request.GET.get('q', '')
#     prompts = Prompt.objects.filter(user=request.user, is_active=True)
    
#     if query:
#         prompts = prompts.filter(
#             Q(title__icontains=query) | 
#             Q(description__icontains=query) | 
#             Q(content__icontains=query)
#         )
    
#     return render(request, 'prompts/search_results.html', {'prompts': prompts, 'query': query})

# # @login_required
# # def export_prompts(request):
# #     prompts = Prompt.objects.filter(user=request.user, is_active=True)
    
# #     export_data = []
# #     for prompt in prompts:
# #         export_data.append({
# #             'title': prompt.title,
# #             'description': prompt.description,
# #             'prompt_text': prompt.prompt_text,
# #             'category': prompt.category.name,
# #             'tags': [tag.name for tag in prompt.tags.all()],
# #             'created_at': prompt.created_at.isoformat(),
# #         })
    
# #     response = HttpResponse(
# #         json.dumps(export_data, indent=2),
# #         content_type='application/json'
# #     )
# #     response['Content-Disposition'] = 'attachment; filename="prompts_export.json"'
# #     return response