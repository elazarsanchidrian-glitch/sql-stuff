

class PetShelter:
    def __init__(self, name):
        self.name = name
        self.pets = []

    def __str__(self):
        pets_string = ""

        for pet in self.pets:
            pets_string += str(pet) + "\n"

        return (
            f"Shelter: {self.name}\n"
            f"Pets:\n"
            f"{pets_string}"
        )

    def add_pet(self, pet):
        """
        Add a new pet to the shelter
        :param pet:
        :return:
        """
        if self.find_pet(pet.name) is None:
            self.pets.append(pet)
        else:
            print(f"A pet with this name {pet.name} already exists.")

    def remove_pet(self, name):
        """
        Remove a pet from the shelter
        :param name:
        :return:
        """
        pet = self.find_pet(name)
        if pet is not None:
            self.pets.remove(pet)

    def find_pet(self, name):
        for pet in self.pets:
            if pet.name == name:
                return pet
        return None

    def get_all_pets(self):
        return self.pets

    def get_number_of_pets(self):
        if len(self.pets) == 0:
            print("There are no pets in the shelter.")
            return 0

        return len(self.pets)

    def show_all_pets(self):
        for pet in self.pets:
            print(pet)




