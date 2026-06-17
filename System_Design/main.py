import threading


class Counter:
    def __init__(self):
        self.current = 0

    def next_value(self):
        value = self.current
        self.current += 1
        return value

counter = Counter()


# def worker():
#     for _ in range(100):
#         print(counter.current, "--------> inside worker")
#         counter.next_value()

employees = ["Samyak","Ram", "Sanjay", "Prerit", "Yogesh"]
def worker():
    for emp in range(len(employees)):
        print(employees[emp])

def worker2():
    employees.pop()



t1 = threading.Thread(target=worker)
t2 = threading.Thread(target=worker2)

print(counter.current, "----------------> after creating thread")

print(counter.current, "----------------> after creating thread before t1 start")
t1.start()
print(counter.current, "----------------> after creating thread t1")
t2.start()
print(counter.current, "----------------> after creating thread t2")


t1.join()

t2.join()
print(employees)

