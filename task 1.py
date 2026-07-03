try:
    with open("sample.txt", "w") as file:
        file.write("Hello World")

    with open("sample.txt", "r") as file:
        print(file.read())

except Exception as e:
    print("Error:", e)
