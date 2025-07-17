from django.urls import path
from . import views

urlpatterns = [

    path('dashboard/', views.dashboard, name='dashboard'),

    path('profile/', views.profile, name='profile'),


    path('prompts/view', views.my_prompts_view, name='my_prompts'),
    path('prompts/create', views.create_prompt, name='create_prompt'),
    path('prompts/edit/<uuid:pk>/', views.edit_prompt, name='edit_prompt'),
    path('prompts/delete/<uuid:pk>/', views.delete_prompt, name='delete_prompt'),


    path('categories/view', views.categories_view, name='categories'),
    path('categories/create', views.create_category, name='create_category'),
    path('categories/delete/<uuid:pk>/', views.delete_category, name='delete_category'),


    path('tags/view', views.tags_view, name='tags'),
    path('tags/create', views.create_tag, name='create_tag'),
    path('tags/delete/<uuid:pk>/', views.delete_tag, name='delete_tag'),


    path('favorites/', views.favorites_view, name='favorites'),
    path('prompt/favorite/<uuid:pk>/', views.toggle_favorite, name='toggle_favorite'),
    
    
    path('analytics/view', views.analytics_view, name='analytics'),
    
    
    path('export_pdf/', views.export_pdf, name='export_pdf'),
]

























# from django.urls import path
# from . import views

# urlpatterns = [
#     # Dashboard
#     path('', views.dashboard, name='dashboard'),
    
#     # Prompt URLs
#     path('prompts/', views.prompt_list, name='prompt_list'),
#     path('prompts/create/', views.prompt_create, name='prompt_create'),
#     path('prompts/<int:pk>/', views.prompt_detail, name='prompt_detail'),
#     path('prompts/<int:pk>/edit/', views.prompt_edit, name='prompt_edit'),
#     path('prompts/<int:pk>/delete/', views.prompt_delete, name='prompt_delete'),
    
#     # Category URLs
#     path('categories/', views.category_list, name='category_list'),
#     path('categories/create/', views.category_create, name='category_create'),
#     path('categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
#     path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    
#     # Tag URLs
#     # path('tags/', views.tag_list, name='tag_list'),
#     # path('tags/create/', views.tag_create, name='tag_create'),
#     # path('tags/<int:pk>/edit/', views.tag_edit, name='tag_edit'),
#     # path('tags/<int:pk>/delete/', views.tag_delete, name='tag_delete'),
    
#     # Search
#     path('search/', views.search_prompts, name='search_prompts'),
    
#     # Export
#     # path('export/', views.export_prompts, name='export_prompts'),
# ]