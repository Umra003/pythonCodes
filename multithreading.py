# Multithreading is a technique in Python that allows multiple threads to execute within a single program,
#  helping different tasks make progress concurrently.
# Instead of doing everything one by one, we divide the work into smaller tasks and let multiple threads handle them.
# A process is a program that is currently running.
# A thread is the smallest unit of execution within a process.

#without multithreading, tasks are executed one after another, 
# which can be time-consuming if tasks involve waiting (like I/O operations).
import time

def task1():
    print("Task 1 started")
    time.sleep(2)   #t tells Python to pause the current thread for 2 seconds.
    print("Task 1 completed")

def task2():
    print("Task 2 started")
    time.sleep(2)
    print("Task 2 completed")

def task3():
    print("Task 3 started")
    time.sleep(2)
    print("Task 3 completed")


task1()
task2()
task3()
# Total time = Approximately 6 seconds.
