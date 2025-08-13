number = int(input("Enter a number"))

if number % 2 == 0 :
    print("Even")
else:
    print("Odd")

name = input("Enter the name: ")

print(f"Hello, {name}! Your name has {len(name)} characters.")


word = input("Enter a word: ")

print(f"Greetings, the word in upper case is {word.upper}")


sentence = input("Enter a sentence")

print(f"Greetings, the split sentence is {sentence.split()}")


whitespace = input("Enter a sentence with extra white spaces: ")

print(f"Greetings, the sentence without white space is:  {whitespace.strip()}")

