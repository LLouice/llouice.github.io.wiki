# 配置
settings.py
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3' | 'django.db.backends.postgresql' | 'django.db.backends.mysql' |'django.db.backends.oracle' 
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}
```

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mydatabase',
        'USER': 'mydatabaseuser',
        'PASSWORD': 'mypassword',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

## migrate
python manage.py check

+ python manage.py makemigrations app  => migrations
    + python manage.py sqlmigrate app 001 查看sql命令
+ python manage.py migrate  => 执行 table 的创建和更新
