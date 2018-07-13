## `error` type
> is a build-in interface

```go
tpye error interface{
    Error() string
}
```

As with fmt.Stringer, the fmt package looks for the error interface when printing values.

### return error
> Functions often return an `error` value, and calling code should handle errors by testing whether the `error` equals `nil`

+ return `error`
```go
func run() error {
	return &MyError{
		time.Now(),
		"it didn't work",
	}
}
```

+ implement error interface (`Error` method)

```go
func (e *MyError) Error() string {
	return fmt.Sprintf("at %v, %s",
		e.When, e.What)
}
```

---
### 附录
```go
package main

import (
	"fmt"
	"time"
)

type MyError struct {
	When time.Time
	What string
}

func (e *MyError) Error() string {
	return fmt.Sprintf("at %v, %s",
		e.When, e.What)
}

func run() error {
	return &MyError{
		time.Now(),
		"it didn't work",
	}
}

func main() {
	if err := run(); err != nil {
		fmt.Println(err)
	}
}

```