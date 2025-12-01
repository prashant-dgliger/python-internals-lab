"""
Asyncio Event Loop Internals
============================

The asyncio event loop is the heart of Python's async programming.
Understanding how it works internally helps write better async code.
"""

import asyncio
import time
import selectors
from collections import deque


def demo_event_loop_concept():
    """Explain the event loop concept."""
    
    print("=" * 60)
    print("EVENT LOOP CONCEPT")
    print("=" * 60)
    
    print("""
WHAT IS AN EVENT LOOP?
──────────────────────
An event loop is a programming pattern that:
1. Waits for events (I/O, timers, etc.)
2. Dispatches events to handlers (callbacks/coroutines)
3. Repeats forever (until stopped)

PSEUDO-CODE:
────────────
    while running:
        # 1. Wait for events
        events = wait_for_events(timeout)
        
        # 2. Process ready callbacks
        for callback in ready_callbacks:
            callback()
        
        # 3. Dispatch events
        for event in events:
            handle_event(event)

ASYNCIO EVENT LOOP COMPONENTS:
──────────────────────────────
┌─────────────────────────────────────────────────────────────┐
│                    EVENT LOOP                                │
├─────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │   Selector   │  │   Ready      │  │   Scheduled      │  │
│  │   (I/O)      │  │   Queue      │  │   (TimerHandle)  │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
│           │                │                  │             │
│           └────────────────┼──────────────────┘             │
│                            ▼                                 │
│                    ┌──────────────┐                         │
│                    │   RUN ONE    │                         │
│                    │   ITERATION  │                         │
│                    └──────────────┘                         │
└─────────────────────────────────────────────────────────────┘
""")


def demo_simple_event_loop():
    """Implement a simplified event loop to understand internals."""
    
    print("\n" + "=" * 60)
    print("SIMPLIFIED EVENT LOOP IMPLEMENTATION")
    print("=" * 60)
    
    class SimpleEventLoop:
        """A minimal event loop for educational purposes."""
        
        def __init__(self):
            self._ready = deque()      # Ready-to-run callbacks
            self._scheduled = []       # Timer-based callbacks
            self._stopping = False
        
        def call_soon(self, callback, *args):
            """Schedule callback to run in next iteration."""
            self._ready.append((callback, args))
        
        def call_later(self, delay, callback, *args):
            """Schedule callback after delay seconds."""
            when = time.time() + delay
            self._scheduled.append((when, callback, args))
            self._scheduled.sort(key=lambda x: x[0])
        
        def run_once(self):
            """Run one iteration of the event loop."""
            # 1. Move scheduled callbacks that are due to ready queue
            now = time.time()
            while self._scheduled and self._scheduled[0][0] <= now:
                _, callback, args = self._scheduled.pop(0)
                self._ready.append((callback, args))
            
            # 2. Run all ready callbacks
            ntodo = len(self._ready)
            for _ in range(ntodo):
                callback, args = self._ready.popleft()
                callback(*args)
        
        def run_forever(self):
            """Run until stop() is called."""
            while not self._stopping:
                self.run_once()
                if not self._ready and not self._scheduled:
                    break
                time.sleep(0.01)  # Avoid busy loop
        
        def stop(self):
            """Stop the event loop."""
            self._stopping = True
    
    # Demo usage
    loop = SimpleEventLoop()
    
    def task1():
        print("  Task 1 executed")
    
    def task2():
        print("  Task 2 executed")
        loop.call_soon(task3)
    
    def task3():
        print("  Task 3 executed (scheduled by task2)")
    
    def delayed_task():
        print("  Delayed task executed")
    
    loop.call_soon(task1)
    loop.call_soon(task2)
    loop.call_later(0.1, delayed_task)
    
    print("Running simple event loop:")
    loop.run_forever()


def demo_coroutines_and_tasks():
    """Explain how coroutines and tasks work with the event loop."""
    
    print("\n" + "=" * 60)
    print("COROUTINES AND TASKS")
    print("=" * 60)
    
    print("""
COROUTINE LIFECYCLE:
────────────────────
1. CREATED: async def creates coroutine function
2. INSTANTIATED: Calling coroutine function returns coroutine object
3. SCHEDULED: Wrapping in Task schedules it on event loop
4. RUNNING: Event loop drives coroutine via send()
5. SUSPENDED: await suspends until awaited thing completes
6. COMPLETED: Coroutine returns or raises

HOW await WORKS:
────────────────
    async def my_coroutine():
        result = await some_async_operation()
        return result

    # When event loop runs this:
    # 1. Calls coro.send(None) to start
    # 2. Coroutine runs until 'await'
    # 3. 'await' yields control back to event loop
    # 4. Event loop runs other tasks
    # 5. When awaited operation ready, event loop resumes coroutine
    # 6. Repeat until coroutine returns

TASK STRUCTURE:
───────────────
┌─────────────────────────────────────────┐
│                 TASK                     │
├─────────────────────────────────────────┤
│  _coro: Wrapped coroutine               │
│  _result: Result when done              │
│  _exception: Exception if failed        │
│  _callbacks: Callbacks when done        │
│  _state: PENDING / CANCELLED / FINISHED │
└─────────────────────────────────────────┘
""")


async def demo_event_loop_methods():
    """Demonstrate key event loop methods."""
    
    print("\n" + "=" * 60)
    print("EVENT LOOP METHODS")
    print("=" * 60)
    
    loop = asyncio.get_running_loop()
    
    print(f"Current loop: {loop}")
    print(f"Loop is running: {loop.is_running()}")
    print(f"Loop is closed: {loop.is_closed()}")
    
    print("""
KEY EVENT LOOP METHODS:
───────────────────────
RUNNING:
  • run_until_complete(coro)  - Run until coroutine completes
  • run_forever()             - Run until stop() called
  • stop()                    - Stop the loop
  • close()                   - Close the loop (can't reuse)

SCHEDULING:
  • create_task(coro)         - Schedule coroutine as Task
  • call_soon(callback)       - Schedule callback for next iteration
  • call_later(delay, cb)     - Schedule callback after delay
  • call_at(when, callback)   - Schedule callback at specific time

I/O:
  • add_reader(fd, callback)  - Watch fd for reading
  • add_writer(fd, callback)  - Watch fd for writing
  • remove_reader(fd)         - Stop watching for reading
  • remove_writer(fd)         - Stop watching for writing

EXECUTION:
  • run_in_executor(exe, fn)  - Run blocking function in thread pool
""")


async def demo_selector_integration():
    """Explain how the event loop uses selectors for I/O."""
    
    print("\n" + "=" * 60)
    print("SELECTOR INTEGRATION (I/O Multiplexing)")
    print("=" * 60)
    
    print("""
HOW I/O MULTIPLEXING WORKS:
───────────────────────────

The event loop uses OS-level I/O multiplexing (select/poll/epoll/kqueue)
to efficiently wait for multiple I/O operations simultaneously.

┌─────────────────────────────────────────────────────────────┐
│                     EVENT LOOP                               │
│                         │                                    │
│                         ▼                                    │
│    ┌────────────────────────────────────────────┐           │
│    │              SELECTOR                       │           │
│    │   (select/poll/epoll/kqueue wrapper)       │           │
│    └────────────────────────────────────────────┘           │
│                         │                                    │
│         ┌───────────────┼───────────────┐                   │
│         ▼               ▼               ▼                   │
│    ┌─────────┐    ┌─────────┐    ┌─────────┐               │
│    │ Socket  │    │ Socket  │    │  Pipe   │               │
│    │   #1    │    │   #2    │    │   #1    │               │
│    └─────────┘    └─────────┘    └─────────┘               │
└─────────────────────────────────────────────────────────────┘

PLATFORM-SPECIFIC SELECTORS:
────────────────────────────
• Linux: epoll (most efficient)
• macOS/BSD: kqueue
• Windows: IOCP (I/O Completion Ports)
• Fallback: select (works everywhere, less efficient)
""")
    
    # Show current selector
    selector = selectors.DefaultSelector()
    print(f"Default selector: {type(selector).__name__}")


async def demo_event_loop_internals():
    """Show internal event loop operation."""
    
    print("\n" + "=" * 60)
    print("EVENT LOOP INTERNAL OPERATION")
    print("=" * 60)
    
    print("""
ONE ITERATION OF THE EVENT LOOP (_run_once):
────────────────────────────────────────────

1. CALCULATE TIMEOUT
   • If ready queue not empty: timeout = 0
   • If scheduled callbacks: timeout = time until next
   • Otherwise: timeout = None (block forever)

2. POLL FOR I/O EVENTS
   • Call selector.select(timeout)
   • This is where the loop "sleeps" efficiently
   • Wakes up when: I/O ready OR timeout expires

3. PROCESS I/O EVENTS
   • For each ready file descriptor:
     • Call registered callback
     • These callbacks often complete Futures

4. PROCESS SCHEDULED CALLBACKS
   • Move due timer callbacks to ready queue
   • call_later/call_at items that are ready

5. PROCESS READY QUEUE
   • Run all callbacks in ready queue
   • Each callback may schedule more work
   • Limited iterations to prevent starvation

6. REPEAT
   • Go back to step 1
""")


async def demo_async_example():
    """Demonstrate async code execution."""
    
    print("\n" + "=" * 60)
    print("ASYNC EXECUTION EXAMPLE")
    print("=" * 60)
    
    async def task(name, delay):
        print(f"  {name}: Starting")
        await asyncio.sleep(delay)
        print(f"  {name}: Finished after {delay}s")
        return f"{name} result"
    
    print("Running concurrent tasks:")
    start = time.time()
    
    # Run tasks concurrently
    results = await asyncio.gather(
        task("Task-A", 0.1),
        task("Task-B", 0.2),
        task("Task-C", 0.15),
    )
    
    elapsed = time.time() - start
    print(f"\nTotal time: {elapsed:.2f}s (not 0.45s because concurrent!)")
    print(f"Results: {results}")


def demo_event_loop_facts():
    """Key facts about the event loop."""
    
    print("\n" + "=" * 60)
    print("KEY FACTS ABOUT EVENT LOOP")
    print("=" * 60)
    
    print("""
📌 EVENT LOOP FACTS TO REMEMBER:

1. CORE CONCEPTS
   • Single-threaded concurrency (not parallelism)
   • Uses cooperative multitasking
   • await is the yield point
   • Never blocks the loop with sync I/O

2. INTERNAL COMPONENTS
   • Ready queue: callbacks to run now
   • Scheduled heap: timed callbacks
   • Selector: OS I/O multiplexing

3. ONE ITERATION
   • Poll for I/O (may sleep here)
   • Process I/O callbacks
   • Process timed callbacks
   • Run ready callbacks

4. COROUTINE EXECUTION
   • Task wraps coroutine
   • Loop drives via send()
   • await suspends to loop
   • Loop resumes when ready

5. I/O MULTIPLEXING
   • epoll (Linux), kqueue (macOS), IOCP (Windows)
   • Efficiently waits for multiple I/O sources
   • Non-blocking I/O required

6. COMMON PATTERNS
   • asyncio.run() - Main entry point
   • asyncio.gather() - Run concurrent tasks
   • asyncio.create_task() - Schedule coroutine
   • await - Suspend until result ready

7. GOTCHAS
   • Don't mix blocking and async I/O
   • Use run_in_executor for blocking calls
   • One loop per thread
   • Debug mode for development
""")


async def main():
    """Run all demos."""
    demo_event_loop_concept()
    demo_simple_event_loop()
    demo_coroutines_and_tasks()
    await demo_event_loop_methods()
    await demo_selector_integration()
    await demo_event_loop_internals()
    await demo_async_example()
    demo_event_loop_facts()


if __name__ == "__main__":
    asyncio.run(main())
