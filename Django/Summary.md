## startproject

```bash
django-admin startproject project
```
```bash
cd project
```

## 创建 app

```py
python manage.py startapp app
```
---

## setting

+ add app to <code> INSTALLED_APPS </code> of root_setting
+ include('app.urls') in root_urls

---

## 创建路由 urls.py

```bash
mkfile app/urls.py
```

### urls.py
>url --> views

```python
from django.conf.urls import url, include
from . import views
urlpatterns = [
    url('^$', views.list),
]

```

### url 函数
>Django 2.0 中使用 path 代替
```python
from django.conf.urls import url
```
url(regex, view, kwargs, name)
+ regex Capture
+ view  HttpRequest, any captured values as postional args or kwargs
+ kwargs any kwargs --> target view
+ name 让从其它地方得以引用 URL, 同时更改 URL 其它部分不用改变
---

## ORM

+ **from django.db import models**
+ **class Article(models.Model)**
    ```python
    models.CharFiled("姓名", max_length=10, default="", unique=True)
    models.PositiveIntegerField("列名")
    models.DateField("会议时间", blank=True, auto_now=True)
    models.TextFiled("列名", blank=True)
    models.BooleanField(default=False)
    ...
    -----------------------------------------
    models.ForeignKey(to, on_delete=None, related_name=None, related_query_name=None, limit_choices_to=None, parent_link=False, to_field=None, db_constraint=True, **kwargs{"verbose_name":"", "blank":True})

    models.ManyToManyField(to, related_name=None, related_query_name=None, limit_choices_to=None, symmetrical=None, through=None, through_fields=None, db_constraint=True, db_table=None, swappable=True, **kwargs)
    ...
    ```
    
    ```python
    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("name", arg=(,))
    ```


    ```python
    class Meta:
        verbose_name = '材料员管理'
        verbose_name_plural = '材料员管理'
    ```

```python
from django.db import models

# Create your models here.
from django.urls import reverse


class Article(models.Model):
    name = models.CharField(max_length=30, default="无题")
    auth = models.CharField(max_length=20)
    pub_date = models.DateTimeField(verbose_name='发布时间', auto_now_add=True)

    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=200)

    def get_absolute_url(self):
        return reverse('author-detail', kwargs={'pk':self.pk})
```

TODO: reverse,app.py

### model 注册
app/admin.py

`admin.site.register(Article)`

## templates

```bash
mkdir templates/app/list.html
```

* {{ var }}
* {{ dict.key }} <=> dict["key"]  eg. {{ column.title }}

* {% if %}
* {% endif %}
* {% extends "base.html"%}
* {% block title %}
* {% endblock title %}





---
## migirations
```python
python manage.py makemigrations
python manage.py migrate
```

## shell
创建管理员
```python
from blog.models import Post
from django.contrib.auth.models import User
user = User.objects.create(username="admin")
user1 = user[0]

Post.objects.create(...)

```
python manage.py createsuperuser


### app.py
```python
from django.apps import AppConfig

class CustomerConfig(AppConfig):
    name = 'customer'
    verbose_name = '客户管理'
```

### run
```bash
python manage.py runserver [8080|0.0.0.0.8000]
```





