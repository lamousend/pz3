class Caesar:
    def __init__(self, shift):
        self.shift=shift
        self.encrypted=''

    def __set__(self, instance, value):
        self.encrypted=''
        for ch in value:
            if ch.isalpha():
                self.encrypted += chr((ord(ch) - 97 + self.shift) % 26 + 97)
            else:
                self.encrypted += ch
        instance.caesar_encrypted = self.encrypted

    def __get__(self, instance, _):
        decrypted = ''
        for ch in self.encrypted:
            if ch.isalpha():
                decrypted += chr((ord(ch) - 97 - self.shift) % 26 + 97)
            else:
                decrypted += ch
        return decrypted


class Atbash:
    def __init__(self):
        self.encrypted = ''

    def __set__(self, instance, value):
        self.encrypted = ''
        for ch in value:
            if ch.isalpha():
                self.encrypted += chr(122 - (ord(ch) - 97))
            else:
                self.encrypted += ch
        instance.atbash_encrypted = self.encrypted

    def __get__(self, instance, _):
        decrypted = ''
        for ch in self.encrypted:
            if ch.isalpha():
                decrypted += chr(122 - (ord(ch) - 97))
            else:
                decrypted += ch
        return decrypted


class Sentence:
    def __init__(self):
        self.atbash_encrypted = None
        self.caesar_encrypted = None

    caesar = Caesar(3)
    atbash = Atbash()

snt = Sentence()
text = 'Sasavot is Slay King 2025'.lower()
print('Исходное предложение:', text)

snt.caesar = text
print('Зашифрованный Цезарь:', snt.caesar_encrypted)
print('Расшифрованный Цезарь:', snt.caesar)

snt.atbash = text
print('Зашифрованный Атбаш:', snt.atbash_encrypted)
print('Расшифрованный Атбаш:', snt.atbash)