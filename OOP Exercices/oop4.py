import string

class Alphabet:
    
    def __init__(self, letters_str, language):
        self.letters = list(letters_str)
        self.lang = language
    
    def print(self):
        print(self.letters)

    def letters_num(self):
        len(self.letters)


class EngAlphabet(Alphabet):

    def __init__(self):
        super().__init__('En', string.ascii_lowercase)

    def is_en_letter(self, letter):
        return letter.lower() in self._Alphabet__letters.lower()

    def letters_num(self):
            return EngAlphabet.__letters_num

    @staticmethod
    def exemple(self):
        print("Enggish exemple:\nDon`t judge a book by it`s cover.")

if __name__ == "__main__":
    eng_alphabet = EngAlphabet()
    eng_alphabet.print()
    print(eng_alphabet.letters_num())
    print(eng_alphabet.is_en_letter('F'))
    print(eng_alphabet.is_en_letter('Щ'))
    EngAlphabet.exemple()