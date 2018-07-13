# views.py

## 非 Generic Views

```python
from django.shortcuts import render, redirect, get_object_or_404, HttpResponseRedirect
```
第一个参数总是 request => HttpRequest

+ request.method == "POST", "GET"
+ request.POST.get("name", "")
+ request.POST.getlist("name", [])
+ request.GET.get("name", "")

```python
[@require_role('admin')]
def index(request, *args, **kwargs):
    ...
    return render(request, "index.html", {"title":titel})
```

### render 
**render(requests, template path, context{}) => `HttpResponse` object**
>   
    render(request, template_name, context=None, 
    content_type=None, status=None, using=None)
    
    Returns a HttpResponse whose content is filled with the result of calling
    django.template.loader.render_to_string() with the passed arguments.

### redirect

**redirect(to, \*args, \*\*kwargs)**
>
    Returns an HttpResponseRedirect to the appropriate URL for the arguments
    passed.

    The arguments could be:

        * A model: the model's `get_absolute_url()` function will be called.

        * A view name, possibly with arguments: `urls.reverse()` will be used
          to reverse-resolve the name.

        * A URL, which will be used as-is for the redirect location.

    By default issues a temporary redirect; pass permanent=True to issue a
    permanent redirect
    
### reverse
**reverse(name arg in urls pattern, args=(,) )**


### 通过 model 操纵数据库
+ get_object(modelClass, id="xxx")
+ modelClass.objects.all()
+ modelClass.objects.filter(group=)








