## json
views.py 中使用 django.utils 的 simplejson dumps 字典为 json

templates 中的  `<script>` 部分 {{ data_from_django}}


或者将数据绑定到一个 html tag 属性上，然后任意的
js 读取该属性得到数据   




### Simplest solution without any additional framework:

```python
results = PCT.objects.filter(code__startswith='a').values('id', 'name')
return JsonResponse({'results': list(results)})

# returns {'results': [{'id': 1, 'name': 'foo'}, ...]}
```

or if you only need the values:

```python
results = PCT.objects.filter(code__startswith='a').values_list('id', 'name')
return JsonResponse({'results': list(results)})

# returns {'results': [[1, 'foo'], ...]}
```
