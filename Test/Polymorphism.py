class Language:
    def translate(self , mean):
        def process_translate(self, mean):
            pass

class Japan(Language):
    def translate(self, mean):
        print(f"Moshi Moshi")

class Myanmar(Language):
    def translate(self, mean):
        print("Mingalarpar")

def process_translate(translate_language, mean):
    translate_language.translate(mean)

if __name__ == "__main__":
    print("--- System with Polymorphism ---")

    Japan = Japan()
    Myanmar = Myanmar()

    process_translate(Japan, "Moshi Moshi")
    process_translate(Myanmar, "Mingalarpar")    



    