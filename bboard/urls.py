from django.urls import path
from django.views.generic import CreateView

from bboard.models import Bb
from bboard.views import (index, by_rubric,
                          BbCreateView, BbRubricBbsView,
                          add_save, add, add_and_save, bb_detail, BbDetailView, BbUpdateView, BbDeleteView)

app_name = 'bboard'

urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),
    # path('add/', CreateView.as_view(model=Bb,
    #                                 template_name='create.html'), name='add'),

    # path('add/save/', add_save, name='add_save'),
    # path('add/', add, name='add'),
    # path('add/', add_and_save, name='add'),

    # path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),

    path('update/<int:pk>/', BbUpdateView.as_view(), name='update'),

    path('delete/<int:pk>/', BbDeleteView.as_view(), name='delete'),

    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),

    path('', index, name='index'),
]



# urlpatterns = [
#     path('add/', BbCreateView.as_view(), name='add'),
#     path('<int:rubric_id>/', by_rubric, name='by_rubric'),
#     path('', index, name='index'),
# ]

# urlpatterns = [
#     path('add/$', BbCreateView.as_view(), name='add'),
#     path('r^(?P<rubric_id>[0-9]*)/$', by_rubric, name='by_rubric'),
#     path('r^$', index, name='index'),
# ] # маршруты на регулярных основах