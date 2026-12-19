class TriangleChecker:

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def is_triangle(self):
        return (self.a + self.b > self.c) and (self.a + self.c > self.b) and (self.b + self.c > self.a)

    def triangle_type(self):
        if self.a <= 0 or self.b <= 0 or self.c <= 0:
            return "Із від'ємними числами нічого не вийде!"
        elif self.is_triangle():
            return "Ура, можна побудувати трикутник!"
        else:
            return "На жаль, з цього трикутник не зробити."