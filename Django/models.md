## Field options

- null 空值在数据库为 NULL
- blank 验证时是否必须
- choices 指定 tuples 作为 choices
- default value | callable object <= 每次产生新对象是自动调用
- primary_key
- unique

## Verbose field names

除了 ForeignKey, ManyToManyField, OneToOneField
其它第一个位置参数作为 verbose_name

```python
poll = models.ForeignKey(
    Poll,
    on_delete=models.CASCADE,
    verbose_name="the related poll",
)
```

## ForeignKey, ManyToMany, OneToOne

- 在多端建立外键, 1 端不做改变
- 1 端(未定义外键字段) \_set 得到 related 多端集合

### ReleatedManager

**\_set**

> 外键的另一端<br>
> 多对多的两端

#### 方法

- add(\*objs, bulk=True)
  > 在 FK 关系下，QuerySet.update() 被调用更新，要求 QuerySet 事先保存过<br>
  > bulk=False 不自动保存添加对象
- create(\*\*kwargs)
- remove(\*objs)
  > FK 下: b.entry_set.remove(e)
  > <=> e.blog=None 要求 Entry.FK(null=True) ,接受 bulk 参数
- clear()
- set(objs, bulk=True, clear=False)
  > clear=False remove then add <br>
  > clear=True clear all then add all

#### m2m 添加

- keyword.news.set([n])
- keyword.news.set([n, n1])

#### m2m optional

`blank = True`

> null 在这里无效

## Saving ManyToManyField

entry.authors.add(alex, joe, john)
