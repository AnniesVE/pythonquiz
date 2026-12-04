#Set intial values 

score = 0 

  

#Q&As 

q1 = "When was rugby school founded?" 

a1 = "1567" 

q2 = "When was rugby (sport) created?" 

a2 = "1845" 

q3 = "How many scholarships does rugby offer?" 

a3 = "4" 

q4 = "What percentage of people who go to rugby are foreign?" 

a4a = "20" 

a4b = "20%" 

q5 = "Who was the first headmaster at rugby?" 

a5 = "William Taverner" 

q6 = "Who is the current headmaster?" 

a6 = "Gareth Parker-Jones" 

q7 = "How many students go to rugby?" 

a7a = "850" 

a7b = "900" 

q8 = "What is the catch phrase for rugby? Capitols and comma's are needed but not fullstops." 

a8 = "Whole person, the whole point" 

  

# Start by welcoming the player 

print("Welcome to Alex Cattons Rugby school quiz!!!") 

  

# Question 1 

user_answer = input(q1) 

if user_answer == a1: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 

  

# Question 2 

user_answer = input(q2) 

if user_answer == a2: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 

  

# Question 3 

user_answer = input(q3) 

if user_answer == a3: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 

  

# Question 4 

user_answer = input(q4) 

if user_answer == a4a or user_answer == a4b: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 

  

# Question 5 

user_answer = input(q5) 

if user_answer == a5: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 

  

# Question 6 

user_answer = input(q6) 

if user_answer == a6: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 

  

# Question 7 

user_answer = input(q7) 

if user_answer > a7a or user_answer < a7b: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 

  

# Question 8 

user_answer = input(q8) 

if user_answer == a8: 

    print("Correct") 

    score = score + 1 

    print("Current score is",score) 

else: 

    print("Incorrect") 

    print("Current score is",score) 
