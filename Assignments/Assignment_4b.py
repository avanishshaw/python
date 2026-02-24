class Grandparent:
    def show_grandparent(self):
        print("I am Grandparent")


class Parent(Grandparent):
    def show_parent(self):
        print("I am Parent")


class Child(Parent):
    def show_child(self):
        print("I am Child")


c1 = Child()
c1.show_grandparent()
c1.show_parent()
c1.show_child()