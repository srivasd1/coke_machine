def main():
    due = 50
    while due > 0:
         print("Amount Due:", due)
         coin = int(input("Insert coin "))
         due = due_update(coin, due)
       
    print("Change owed", due)

def due_update(coin, due):
	if coin not in {25, 10, 5}:
		return due
	else:	
		return due - coin


if __name__ == "__main__":
    main()


