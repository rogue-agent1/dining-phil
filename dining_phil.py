#!/usr/bin/env python3
"""dining_phil - Dining philosophers synchronization."""
import sys, threading, time, random
def simulate(n=5, meals=3):
    forks=[threading.Lock() for _ in range(n)]; eaten=[0]*n
    def philosopher(pid):
        for _ in range(meals):
            left,right=min(pid,(pid+1)%n),max(pid,(pid+1)%n)
            forks[left].acquire(); forks[right].acquire()
            eaten[pid]+=1
            print(f"  Philosopher {pid} eating (meal {eaten[pid]})")
            time.sleep(random.uniform(0.01,0.03))
            forks[right].release(); forks[left].release()
            time.sleep(random.uniform(0.01,0.02))
    threads=[threading.Thread(target=philosopher,args=(i,)) for i in range(n)]
    for t in threads: t.start()
    for t in threads: t.join(timeout=30)
    print(f"Meals eaten: {eaten} (total: {sum(eaten)})")
if __name__=="__main__": simulate()
