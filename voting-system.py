can1 = "Bongbong Marcos"
count1 = 0
can2 = "Leni Robredo"
count2 = 0
can3 = "Manny Pacquiao"
count3 = 0
can4 = "Isko Moreno"
count4 = 0
can5 = "Ping Lacson"
count5 = 0

winner = ""

print("List of Candidates:")
print("1.", can1)
print("2.", can2)
print("3.", can3)
print("4.", can4)
print("5.", can5)

voters = int(input("\nPlease enter the number of voters: "))

# Loop 10 times for 10 voters
for i in range(voters):
    vote = int(input(f"\nVoter {i+1}, enter the number of your chosen candidate: "))
    
    if vote == 1:
        print("You voted for", can1)
        count1 += 1
    elif vote == 2:
        print("You voted for", can2)
        count2 += 1
    elif vote == 3:
        print("You voted for", can3)
        count3 += 1
    elif vote == 4:
        print("You voted for", can4)
        count4 += 1
    elif vote == 5:
        print("You voted for", can5)
        count5 += 1
    else:
        print("Invalid vote. Please select a valid candidate number.")

# After loop, show results

print("\nVote Summary:")
print(can1 + " received", count1, "vote(s).")
print(can2 + " received", count2, "vote(s).")
print(can3 + " received", count3, "vote(s).")
print(can4 + " received", count4, "vote(s).")
print(can5 + " received", count5, "vote(s).")

max_votes = max(count1, count2, count3, count4, count5)
if max_votes == count1:
    winner = can1
elif max_votes == count2:
    winner = can2
elif max_votes == count3:
    winner = can3
elif max_votes == count4:
    winner = can4
elif max_votes == count5:
    winner = can5

print("\nThe winner is", winner, "with", max_votes, "vote(s).")
