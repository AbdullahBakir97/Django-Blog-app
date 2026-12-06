from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views import generic
from .models import Post

'''
by default : 
model_opration
template_name = post_list.html
context_name = post_list or object_list 

'''
class PostList(generic.ListView):
    model = Post


'''
by default :
temlate_name = post_details.html
context_name = post or object
    
'''
class PostDetail(generic.DetailView):
    model = Post


class PostCreate(LoginRequiredMixin, generic.CreateView):
    model = Post
    fields = ['title', 'content', 'image', 'publish_date', 'tags']
    success_url = '/blog/'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class OwnerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        user = self.request.user
        return user.is_superuser or self.get_object().author_id == user.id


class PostEdit(OwnerRequiredMixin, generic.UpdateView):
    model = Post
    fields = ['title', 'content', 'image', 'publish_date', 'tags']
    success_url = '/blog/'
    template_name = 'posts/edit_post.html'


class PostDelete(OwnerRequiredMixin, generic.DeleteView):
    model = Post
    success_url = '/blog/'

