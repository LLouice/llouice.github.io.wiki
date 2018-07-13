# interactive Python shell
```bash
python manage.py shell
```

## model 操纵 database
* model.objects.all()
* model.object.get(pub_date__year=)
* model.object.filter(id=)
* model.object.filter(question_text__startwith="")

## shell
```python
b = Blog(name="",...)
b.save()  <=> INSERT
```
create() method: create and save an object

### add ManyToManyField
首先保证所有对象在数据库中存在, 也就是已经 save()
然后使用 add 方法而不是直接赋值添加关联

### QuerySet
QuerySet <=> SELECT
+ filters <=> WHERE, LIMIT

#### Field lookups

`WHERE` clause for filter(), exclude(), get()

**双划线: 一级级寻找 field, looup 限定**
**filed__lookuptype=value**

lookuptype
1. exact
2. iexact
>case-insenstive match 不区分大小写
3. contains, icontains
4. startswith, endswith, istartswith, iendswith
5. in
6. gt, gte, lt, lte
7. range
>dates, numbers, characters
8. date, year, month, day, week, week_day, quarter, time, hour, minute, second
>datetime field --> date<br>
datetime, date 提取
week: 1-52 or 53
weekday: Monday=1
quarter(Django 2.0) 季度
time: __time = datetime.time
hour: datetime, time --> hour 0--23
minute: datetime, time --> minute 0--59

9. isnull
>True or False
10. regex, iregex

链式查询, 惰性查询

#### Retrieving a single object with get()

#### slice
不支持负索引, 有 step 参数会立即求值

#### not cached
* [entry for entry in queryset]
* bool(queryset)
* entry in queryset
* list(queryset)

#### Complex lookup with Q object
filter 的关键字参数限定 是 AND
```python
from django.db.models import Q
```