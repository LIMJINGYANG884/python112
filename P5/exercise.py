even_number = list(range(1,10))
#expectation: filter even numeber 
even_number = [i for i  in even_number if i%2==0]
print(even_number)

alphabet = ["a", "b", "c", "d", "e"]
#expectation: filter vowel 
vowels = [a for a in alphabet if a in "aeiou"]
print(vowels)

text = "I am not sleepy, my eyes are wide open"
#expectation: remove all vowels from the string
text = [i for i in text if i.lower() not in "aeiou"]
print(text)
print("".join(text))

text = "I am not sleepy, my eyes are wide open"
#expectation: remove all vowels from the string. 
#plus "A" ine every filtered string
text = [c + "A" for c in text if c.lower() not in "aeiou"]
print(text)
print("".join(text))
