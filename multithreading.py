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
    time.sleep(2)   # tells Python to pause the current thread for 2 seconds.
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
t1.start() #start() method initiates the thread's execution.
t2.start()
t3.start()
t1.join() #join() method waits for the thread to complete before moving on to the next line of code.
t2.join()
t3.join()
# Total time = Approximately 2 seconds (rather than 6 seconds).The tasks don't have to wait for one another to finish.
#start() creates and starts a separate thread of execution. You should not call start() twice on the same thread object.


import threading
import time

def download_file(file_name):

    print(file_name, "download started")

    time.sleep(3)

    print(file_name, "download completed")


t1 = threading.Thread(target=download_file, args=("Photo",))#passing arguments to the target function using args parameter. The args parameter takes a "tuple" of arguments to be passed to the target function.
t2 = threading.Thread(target=download_file, args=("Video",))
t3 = threading.Thread(target=download_file, args=("PDF",))


t1.start()
t2.start()
t3.start()


t1.join()
t2.join()
t3.join()

print("All downloads completed")


#main thread and child threads:
# Whenever you run a Python program, Python starts with one main thread.
# When you create additional threads, they are often called child threads.
import threading

def task():
    print("Child thread is running")

print("Main thread started")

t1 = threading.Thread(target=task)

t1.start()

t1.join()

print("Main thread finished")
#Main thread executes the main program.
# Child thread executes the task() function.
# Main thread waits for the child thread because of join().


#concept of lock in multithreading:
# A lock is a synchronization mechanism that allows only one thread to access a shared resource at a time. 
# It prevents race conditions and ensures data integrity when multiple threads are trying to modify the same resource.
#(A lock allows only one thread at a time to access a protected section of code.)
# lock = threading.Lock()
import threading

balance = 1000

lock = threading.Lock()

def withdraw():
    global balance

    with lock:
        if balance >= 500:
            balance = balance - 500
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance")

t1 = threading.Thread(target=withdraw)
t2 = threading.Thread(target=withdraw)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance:", balance)


