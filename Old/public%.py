class Text_Access:
    def __init__(self):
        self.public = "public" #ဘဃ်နေရာကမဆို call လို့ရ
        self._protected = "protected"#_ class အောက်နဲ့ sub class အောက်မှာသုံး
        self.__private = "private"#__

text_obj = Text_Access()

print(text_obj.public)
print(text_obj._protected)
print(text_obj._Text_Access__private)# private call ချင် class nameကိုသုံး




