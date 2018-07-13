## Namespacing URL names

* set application namespace
```python
app_name = "polls"
```
* url reverse
```python
"{% url "detail" arg %}"
```

## URL Reverse

* In templates: Using the  `url` template tag.
* In Python code: Using the `reverse()` function.
* In higher level code related to handling of URLs of Django model instances: The `get_absolute_url()` method.

