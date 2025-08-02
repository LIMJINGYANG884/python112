sentence = "python, is, awesome, and, fun"
#epected output: Python Is Awesome And Fun
print(sentence.replace(",", " ").title())

text = " HeLlo WorlD "
# expected output: "Hello Python!"
print(text.strip().title().replace("World","Python")+"!")