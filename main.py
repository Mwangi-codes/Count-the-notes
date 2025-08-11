#Taking total amount as input from the user
Amount = int(input("Please enter amount for withdrawal: "))

#Calculating the number of notes of different denomiations
note_1 = Amount // 100
note_2 = (Amount % 100) // 50
note_3 = ((Amount % 100) % 50) // 10

print("Notes of sh100 :", note_1)
print("Notes of sh50 :", note_2)
print("Notes of sh10 :", note_3)