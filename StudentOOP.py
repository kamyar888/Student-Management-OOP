class Student:
    def __init__(self, fn, ln, cm, rt, sl, lv):
            self.first_name = fn
            self.last_name = ln
            self.code_meli = cm
            self.reshteh_tahsili = rt
            self.score_list = sl
            self.list_vahed = lv

    def GPA_Solver(self):
            total = 0
            for i in range(len(self.score_list)):
                total += self.score_list[i] * self.list_vahed[i]
                return round(total / sum(self.list_vahed), 2)

    def set_vaziat(self, moadel):
            if 17 <= moadel <= 20:
                return "momtaz"
            elif 12 <= moadel < 17:
                return "adi"
            else:
                    return "mashrot"

    def Auth_fn(self):
            if not self.first_name or self.first_name.strip() == "":
                return "name khali ast"
            if any(ch.isdigit() for ch in self.first_name):
                return "name shamel adad ast"
            if len(self.first_name) < 2:
                return "name kootah ast"

    def Auth_ln(self):
            if not self.last_name or self.last_name.strip() == "":
                return "last name khali ast"
            if any(ch.isdigit() for ch in self.last_name):
                return "last name shamel adad ast"
            if len(self.last_name) < 3:
                return "last name kootah ast"

    def Auth_cm(self):
            if not self.code_meli or len(self.code_meli) != 10:
                return "code meli bayad 10 ragham bashad"
            if not self.code_meli.isdigit():
                return "code meli shamel harf ast"

            try:
                with open("students.txt", "r") as file:
                    for line in file:
                        if self.code_meli in line:
                            return "code meli tekrari ast"
            except FileNotFoundError:
                pass                                                    

    def Auth_rt(self):
        reshte = ["مدیریت مالی", "حسابداری", "اقتصاد", "مهندسی کامپیوتر"]
        if self.reshteh_tahsili not in reshte:
            return "reshteh tahsili motabar nist"

    def Auth_sl(self):
        if not isinstance(self.score_list, list) or len(self.score_list) > 10:
            return "score list motabar nist"
        for i, score in enumerate(self.score_list):
            if not isinstance(score, (int, float)):
                return f"nomre {i+1} adad nist"
            if not 0 <= score <= 20:
                return f"nomre {i+1} khaarej az baze ast"

    def Auth_lv(self):
        if not isinstance(self.list_vahed, list) or len(self.list_vahed) != len(self.score_list):
            return "vahed ha motabar nistand"
        for i, vahed in enumerate(self.list_vahed):
            if not isinstance(vahed, int):
                return f"vahed {i+1} adad sahih nist"
            if not 1 <= vahed <= 4:
                return f"vahed {i+1} khaarej az baze ast"

    def Save(self):
        errors = [
            self.Auth_fn(),
            self.Auth_ln(),
            self.Auth_cm(),
            self.Auth_rt(),
            self.Auth_sl(),
            self.Auth_lv()
        ]

        for err in errors:
            if err:
                print(err)
                return

        moadel = self.GPA_Solver()
        vaziat = self.set_vaziat(moadel)

        with open("students.txt", "a") as file:
            file.write(f"name: {self.first_name} {self.last_name}\n")
            file.write(f"code meli: {self.code_meli}\n")
            file.write(f"reshteh: {self.reshteh_tahsili}\n")
            file.write(f"moadel: {moadel}\n")
            file.write(f"vaziat: {vaziat}\n")
            file.write("----------\n")

        print("saved successfully")

s1 = Student("فیروز ", "کریمی", "0161323823", "مدیریت مالی", [18, 15, 12.5], [3, 3, 2])
s1.Save()

