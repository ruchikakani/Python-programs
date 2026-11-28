class College:

    def branch(self):
        self.ce = []
        self.it = []

    def students(self):
        for i in range(5):
            b = input("Enter Branch (CE/IT): ").upper()
            sid = int(input("Enter Student ID: "))

            if b == "CE":
                self.ce.append(sid)
            elif b == "IT":
                self.it.append(sid)

        print("CE Students:", self.ce)
        print("IT Students:", self.it)


c = College()
c.branch()
c.students()