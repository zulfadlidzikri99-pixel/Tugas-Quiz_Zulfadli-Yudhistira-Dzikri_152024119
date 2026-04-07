import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def p1():
    print("P1 ambil R1")
    lock1.acquire()

    time.sleep(1)

    print("P1 menunggu R2")
    lock2.acquire()

    print("P1 selesai")
    lock2.release()
    lock1.release()

def p2():
    print("P2 ambil R2")
    lock2.acquire()

    time.sleep(1)

    print("P2 menunggu R1")
    lock1.acquire()

    print("P2 selesai")
    lock1.release()
    lock2.release()


t1 = threading.Thread(target=p1)
t2 = threading.Thread(target=p2)

t1.start()
t2.start()

t1.join()
t2.join()