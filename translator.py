from deep_translator import MyMemoryTranslator
print("My New Program Is Running")
print("Welcome to the Language Translator!")
text = input("Enter text to translate: ")
target = input("Enter target language: ").strip().lower()
translation = MyMemoryTranslator(source='english', target=target).translate(text)
print("Testing translation...")
print("Translated text:", translation)

