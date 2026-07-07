class FamilyMember:
    def __init__(self,eye_color,height_cm):
        self.eye_color=eye_color
        self.height_cm=height_cm
    def show_traits(self):
        print("eye color:",self.eye_color)
        print("height (cm):",self.height_cm)
class Kid(FamilyMember):
    def __init__(self,name,age,eye_color,height_cm):
        self.name=name
        self.age=age
        super().__init__(eye_color,height_cm)
    def show_traints(self):
        print("name:",self.name)
        print("age:",self.age)
        super().show_traints()
    def favourite_hobby(self,hobby):
        print(self.name,"loves",hobby)
child= Kid("maya",10,"brown",140)
child.show_traits()
child.favourite_hobby("painting")
print("is a kid a subclass of familymembers?",issubclass(Kid,FamilyMember))

