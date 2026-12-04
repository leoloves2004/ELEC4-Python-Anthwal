# Name: Leomhel P. Anthwal
# Section: IV-BSIT-C
# Activity: P8 - Inheritance and Polymorphism
# Date: 2026-11-17
# Reference: Developed with ai assistance; review and explain before submitting.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"I am {self.name}, {self.age} years old."


class Student(Person):
    def __init__(self, name, age, student_id, section):
        super().__init__(name, age)
        self.student_id = student_id
        self.section = section

    def introduce(self):
        return (f"I am student {self.name}, {self.age} years old. "
                f"My ID is {self.student_id} and my section is {self.section}.")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"I am teacher {self.name}, {self.age} years old. I teach {self.subject}."


def main():
    print("Leomhel P. Anthwal | IV-BSIT-C | P8 Inheritance and Polymorphism")
    print("The following people and ages are fictional demonstration data.")
    people = [Person("Alex Reyes", 30),
              Student("Sam Rivera", 21, "2026-004", "IV-BSIT-C"),
              Teacher("Pat Santos", 35, "Python Programming")]
    # The same method call selects the implementation of each object's class.
    for person in people:
        print(person.introduce())


if __name__ == "__main__":
    main()

# Student and Teacher inherit the shared name and age attributes from Person.
# Each child calls super().__init__() to initialize these common attributes.
# Each child overrides introduce() to describe its particular role.
# The people list demonstrates polymorphism because the same introduce() call
# runs different implementations depending on the object's class.
