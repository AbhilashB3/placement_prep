class Employee:

    company = "TechVerse"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary
        Employee.employee_count += 1

    def get_salary(self):
        return self.__salary

    def update_salary(self, salary):
        if salary <= 0:
            raise ValueError("Salary must be positive")

        self.__salary = salary

    def work(self):
        raise NotImplementedError

    @classmethod
    def total_employees(cls):
        return cls.employee_count

    @staticmethod
    def validate_name(name):
        return isinstance(name, str) and len(name.strip()) >= 3



class Developer(Employee):

    def work(self):
        return f"{self.name} is developing software"


class Tester(Employee):

    def work(self):
        return f"{self.name} is testing software"


class Designer(Employee):

    def work(self):
        return f"{self.name} is designing UI"


class Task:

    def __init__(self, title, points):
        self.title = title
        self.points = points
        self.completed = False

    def complete_task(self):
        if self.completed:
            raise ValueError("Task already completed")

        self.completed = True
        return self.points

class Project:

    def __init__(self, project_name):
        self.project_name = project_name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def show_tasks(self):
        for task in self.tasks:
            status = "Completed" if task.completed else "Pending"
            print(task.title, status)



class GameEngine:

    def __init__(self, player):
        self.player = player
        self.xp = 0
        self.level = 1

    def complete_mission(self, task):
        earned_xp = task.complete_task()
        self.xp += earned_xp

        print(f"Mission completed!")
        print(f"XP earned: {earned_xp}")

        if self.xp >= self.level * 100:
            self.level += 1
            print("Congratulations! Level up!")



dev = Developer("Arun", 50000)
tester = Tester("Priya", 40000)

project = Project("AI Chatbot")

task1 = Task("Build chatbot interface", 50)
task2 = Task("Test chatbot responses", 100)

project.add_task(task1)
project.add_task(task2)

game = GameEngine(dev)

print(dev.work())
print(tester.work())

game.complete_mission(task1)
game.complete_mission(task2)

project.show_tasks()
print("Total XP:", game.xp)
print("Current level:", game.level)