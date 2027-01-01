languages = ["Python", "JavaScript", "TypeScript"]


languages.append("Go")
languages.insert(1, "Rust")
languages.extend(["C", "C++"])

languages.remove("Rust")

print("Python" in languages)
print(len(languages))
print(languages)
