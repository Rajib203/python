class person:
    name="rajib"
    occupation="developer"
    def info(self):
        print(f"{self.name} is a good {self.occupation}")

a=person()
b=person()
a.name="hina"
a.occupation="cook"
b.name="rajib"
b.occupation="dev"
a.info()
b.info()
