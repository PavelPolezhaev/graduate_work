from django.urls import path, include

from publications.apps import PublicationsConfig
from publications.views import PublicationListView, PublicationCreateView, PublicationDetailView, PublicationDeleteView, PublicationUpdateView

app_name = PublicationsConfig.name

urlpatterns = [
    path("", PublicationListView.as_view(), name="publication_list"),
    path("publication_create/", PublicationCreateView.as_view(), name="publication_create"),
    path("publication/<int:pk>/delete", PublicationDeleteView.as_view(), name="publication_delete"),
    path("publication/<int:pk>/update", PublicationUpdateView.as_view(), name="publication_update"),
    path("publication_detail/<int:pk>", PublicationDetailView.as_view(), name="publication_detail")
]
