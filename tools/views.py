from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.contrib import messages
from .models import AITool
from .forms import AIToolForm, CommentForm
from news.models import Comment


class AIToolListView(ListView):
    model = AITool
    template_name = 'tools/tool_list.html'
    context_object_name = 'tools'
    paginate_by = 12

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # make sure template can safely reference search_query even when not searching
        context['search_query'] = ''
        return context


class AIToolDetailView(DetailView):
    model = AITool
    template_name = 'tools/tool_detail.html'
    context_object_name = 'tool'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['news_articles'] = self.object.news_articles.all()
        context['comments'] = self.object.comments.filter(approved=True)
        context['comment_form'] = CommentForm()
        return context

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.view_count += 1
        self.object.save()
        return super().get(request, *args, **kwargs)


class AIToolCreateView(CreateView):
    model = AITool
    form_class = AIToolForm
    template_name = 'tools/tool_form.html'
    success_url = reverse_lazy('tools:tool_list')

    def form_valid(self, form):
        messages.success(self.request, f'AI Tool "{form.cleaned_data["name"]}" added successfully!')
        return super().form_valid(form)

    def form_invalid(self, form):
        for error in form.errors.values():
            messages.error(self.request, str(error))
        return super().form_invalid(form)


class AIToolUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = AITool
    form_class = AIToolForm
    template_name = 'tools/tool_form.html'
    success_url = reverse_lazy('tools:tool_list')

    def test_func(self):
        return self.request.user.is_staff

    def form_valid(self, form):
        messages.success(self.request, f'AI Tool "{form.cleaned_data["name"]}" updated successfully!')
        return super().form_valid(form)


class AIToolDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = AITool
    template_name = 'tools/tool_confirm_delete.html'
    success_url = reverse_lazy('tools:tool_list')

    def test_func(self):
        return self.request.user.is_staff

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Tool deleted successfully!')
        return super().delete(request, *args, **kwargs)


def tool_search(request):
    query = request.GET.get('q', '')
    tools = AITool.objects.all()

    # Case-insensitive search across name, description, and company
    if query:
        tools = tools.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(company__icontains=query)
        )

    return render(request, 'tools/tool_list.html', {
        'tools': tools,
        'search_query': query,
    })


def add_comment(request, pk):
    tool = get_object_or_404(AITool, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.tool = tool
            comment.save()
            messages.success(request, 'Thank you! Your comment is awaiting moderation.')
        else:
            messages.error(request, 'Error submitting comment. Please check your input.')
    return redirect('tools:tool_detail', pk=pk)
