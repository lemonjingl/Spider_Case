# 理解和入门 asyncio



下面通过具体的代码示例来进一步帮助你理解和入门`asyncio`，我们会按照相关概念逐步展开：

## 1. 理解`coroutine function`和`coroutine object`

首先，定义一个简单的`coroutine function`，调用它会返回一个`coroutine object`，但不会运行其中的代码。

```python
import asyncio

# 定义一个coroutine function
async def hello():
    print("Hello")
    await asyncio.sleep(1)
    print("World")
    return "Done"

# 调用coroutine function，返回一个coroutine object
coro = hello()
print(f"coro是一个coroutine object: {asyncio.iscoroutine(coro)}")
```

## 2. 进入`async`模式并运行`coroutine`



使用`asyncio.run`进入`async`模式，它会建立`event loop`并将传入的`coroutine`变成第一个`task`。

```python
import asyncio

async def hello():
    print("Hello")
    await asyncio.sleep(1)
    print("World")
    return "Done"

# 使用asyncio.run进入async模式
result = asyncio.run(hello())
print(f"coroutine的返回值: {result}")
```

## 3. 在`async`模式下增加`task`

当`await`一个`coroutine`时，`coroutine`会被包装成`task`，并告知`event loop`。

```python
import asyncio

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)
    return what

async def main():
    print(f"开始时间: {asyncio.get_running_loop().time()}")

    # 等待一个coroutine
    result = await say_after(2, 'Hello')
    print(f"结果: {result}")

    print(f"结束时间: {asyncio.get_running_loop().time()}")

# 进入async模式
asyncio.run(main())
```

## 4. 同时运行多个`task`

使用`asyncio.gather`可以同时运行多个`coroutine`，它们会被隐式地转换为`task`。

```python
import asyncio

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)
    return what

async def main():
    # 同时运行多个coroutine
    task1 = say_after(1, 'Hello')
    task2 = say_after(2, 'World')

    results = await asyncio.gather(task1, task2)
    print(f"所有任务的返回值: {results}")

# 进入async模式
asyncio.run(main())
```

## 代码解释

- **`coroutine function`和`coroutine object`**：使用`async def`定义的函数就是`coroutine function`，调用它会返回`coroutine object`。
- **`asyncio.run`**：进入`async`模式，建立`event loop`，并将传入的`coroutine`作为第一个`task`运行。
- **`await`**：当`await`一个`coroutine`时，它会被包装成`task`，并暂停当前`task`，等待该`task`完成。
- **`asyncio.gather`**：可以同时运行多个`coroutine`，它们会被隐式地转换为`task`，并等待所有`task`完成。

通过这些示例，你可以更好地理解`asyncio`中的`coroutine`、`task`和`event loop`的概念，以及如何使用它们来实现异步编程。



## 内容概述：

#### 1. asyncio 概述



`asyncio` 是 Python 中用于实现异步编程的库。虽然 `async` 是新引入的语法，但它本质上是单进程单线程的程序，不能提升运算速度。不过，它非常适合处理需要等待的任务，例如网络通讯。其核心是 `event loop`，它就像一个大脑，负责决定执行哪些可执行的任务。

#### 2. 任务执行特点



在 `asyncio` 中，同一时刻只能有一个任务执行，不存在系统级的上下文切换。与线程不同，每个任务需要主动告知 `event loop` 自己已经完成，这样 `event loop` 才能安排其他任务执行。这种方式的好处是不存在竞争冒险问题，能够明确每个任务的结束时间。

#### 3. 关键概念：协程（coroutine）和任务（task）



- 协程（coroutine）

  ：

  - **协程函数（coroutine function）**：使用 `async def` 定义的函数。
  - **协程对象（coroutine object）**：调用协程函数时返回的对象，调用协程函数不会运行其中的代码。

- **任务（task）**：协程只有变成任务后才能被执行。

#### 4. 运行协程代码的步骤



- **进入异步模式**：正常的 Python 代码运行在同步（synchronize）模式下，要切换到异步（asynchronize）模式，让 `event loop` 控制程序，可使用 `asyncio.run` 函数。该函数接受一个协程作为参数，它会完成两件事：建立 `event loop`，并将传入的协程变成 `event loop` 中的第一个任务。
- **将协程变成任务**：进入异步模式后，可通过一些方式将协程转换为任务。

#### 5. 等待协程时的操作



当使用 `await` 一个协程时，会发生以下几件事：



- 协程被包装成一个任务，并告知 `event loop` 有新任务。
- 当前任务会告知 `event loop` 自己需要等待该任务完成后才能继续执行。
- 当前任务会暂停执行（`yield` 出去），将控制权交还给 `event loop`。
- 当 `event loop` 再次安排当前任务运行时，会获取被等待协程的返回值并保存起来。

#### 6. 任务和事件循环的关系



- `event loop` 决定执行哪个任务，任务无法控制 `event loop` 选择执行哪个任务，只能告知 `event loop` 自己在等待哪个任务。
- `event loop` 运行任务时，任务必须显式地将控制权交还给 `event loop`，交还控制权的方式有使用 `await` 和函数运行完毕。
- 虽然协程编程是并发的，但同一时刻实际上只有一段代码在运行，它主要是利用代码中的等待时间来提高效率。如果代码中没有等待操作，协程编程不会带来明显的优势。

#### 7. 协程隐式转换为任务的情况



- 直接使用 `await` 协程时，协程会被隐式地转换为任务。
- 使用 `asyncio.gather` 函数时，传入的协程会被隐式地转换为任务并执行。

#### 8. 获取协程的返回值



要获取协程的返回值，需要使用 `await`，将返回值赋给一个变量，例如 `result = await some_coroutine()`。

### 总结

`asyncio` 是 Python 中用于异步编程的库，核心是 `event loop`。理解 `asyncio` 需要掌握协程（包括协程函数和协程对象）和任务的概念。运行协程代码需要先使用 `asyncio.run` 进入异步模式，然后将协程转换为任务。使用 `await` 可以将协程包装成任务，并在等待过程中进行任务调度。协程编程主要利用代码中的等待时间提高效率，同一时刻只有一个任务执行，且任务需要显式地将控制权交还给 `event loop`。协程在直接 `await` 或放入 `asyncio.gather` 中时会被隐式转换为任务，获取协程返回值需要使用 `await`。