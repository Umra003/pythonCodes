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


#using multithreading, we can run these tasks concurrently, 
#  which can significantly reduce the total execution time.
import threading  #This module provides functions and classes to create and manage threads.
import time
def task1():
    print("using multithreading Task 1 started")
    time.sleep(2)
    print("task1 completed")

def task2():
    print("using multithreading Task 2 started")
    time.sleep(2)
    print("task2 completed")

def task3():
    print("using multithreading Task 3 started")
    time.sleep(2)
    print("task3 completed")

t1=threading.Thread(target=task1) #t1,t2,t3 are thread objects created using the threading.
t2=threading.Thread(target=task2)
t3=threading.Thread(target=task3)  #threading.Thread creates a new thread.target specifies which function the thread should execute.
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
# Total time = Approximately 2 seconds (rather than 6 seconds).The tasks don't have to wait for one another to finish.

