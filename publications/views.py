from django.views.generic import ListView, DeleteView, CreateView, DetailView, UpdateView
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.db.models import Q

from publications.models import Publication
from publications.forms import PublicationsForm  # ← форма импортирована
from users.models import Subscription, PAID


class PublicationCreateView(LoginRequiredMixin, CreateView):
    """Контроллер для создания публикации"""
    model = Publication
    form_class = PublicationsForm
    success_url = reverse_lazy("publications:publication_list")

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PublicationDeleteView(LoginRequiredMixin, DeleteView):
    """Контроллер для удаления публикации"""
    model = Publication
    success_url = reverse_lazy("publications:publication_list")

    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        if request.user == self.object.author:
            return super().dispatch(request, *args, **kwargs)
        raise PermissionDenied("У вас нет прав для удаления этой публикации")


class PublicationUpdateView(LoginRequiredMixin, UpdateView):
    """Контролер для обновления публикации"""
    model = Publication
    form_class = PublicationsForm
    success_url = reverse_lazy("publications:publication_list")

    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        if request.user == self.object.author:
            return super().dispatch(request, *args, **kwargs)
        raise PermissionDenied("У вас нет прав для редактирования этой публикации")


class PublicationDetailView(DetailView):
    """Контроллер для просмотра публикации"""
    model = Publication

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        publication = self.get_object()

        publication.views_count += 1
        publication.save()

        has_subscription = False
        if self.request.user.is_authenticated:
            has_subscription = Subscription.objects.filter(
                user=self.request.user,
                status=PAID
            ).exists()

        context['has_subscription'] = has_subscription
        return context


class PublicationListView(ListView):
    """Контроллер для получения списка публикаций"""
    model = Publication
    paginate_by = 9

    def get_queryset(self):
        queryset = Publication.objects.all()

        if not self.request.user.is_authenticated:
            queryset = queryset.filter(is_paid=False)
        else:
            has_subscription = Subscription.objects.filter(
                user=self.request.user,
                status=PAID
            ).exists()

            if not has_subscription:
                queryset = queryset.filter(is_paid=False)

        return queryset

