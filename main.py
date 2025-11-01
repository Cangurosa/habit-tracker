import pandas as pd
from datetime import date
import os

FILE = "habits.csv"

# Se il file non esiste o è vuoto, crealo con le colonne
if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
    df = pd.DataFrame(columns=["habit", "date", "completed"])
else:
    df = pd.read_csv(FILE)


def add_habit():
    habit = input("Insert the habit name: ")
    df.loc[len(df)] = [habit, date.today(), False]
    print(f"Habit '{habit}' inserted succesfully")

def mark_done():
    habit = input("What habit you completed today? ")
    df.loc[len(df)] = [habit, date.today(), True]
    print(f"Habit '{habit}' completed")

def show_summary():
    if df.empty:
        print("There are not habits!")
        return
    else:
        summary = df.groupby("habit")['completed'].sum()
        print(summary)


def save_data():
    df.to_csv(FILE, index=False)



def menu():
    while True:
        print("\n--- Habit Tracker---")
        print("1. Add habit")
        print("2. Mark done")
        print("3. Show Summary")
        print("0. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_habit()
        elif choice == '2':
            mark_done()
        elif choice == '3':
            show_summary()
        elif choice == '0':
            save_data()
            print("Completed save")
            break
        else:
            print("Not valid choice, please retry")


if __name__ == "__main__":
    menu()
