#========================
#     SKILL QUEST
#========================
import json
data={
    "skills":{},
    "total_xp":0,
    "total_hours":0,
    "achievements":[]
}

def save_data():
    with open("skills.json","w") as file:
        json.dump(data,file,indent=4)

def load_data():
    global data
    try:
        with open("skills,json","r") as file:
            data=json.load(file)
    except FileNotFoundError:
        save_data()
def check_achievements():
    if data["total_hours"]>=1 and "First Study" not in data["achievements"]:
        data["achievements"].append("First Study")
        print("\n🏆Achievement unlocked: First study!")
    if data["total_hours"]>=5 and "5 hours studied" not in data["achievements"]:
        data["achievements"].append("5 hours studied")
        print("\n🏆Achievement unlocked: 5 hours studied!")  
    if data["total_xp"]>=500 and "500 XP CLUB" not in data["achievements"]:
        data["achievements"].append("500 XP CLUB")
        print("\n🏆Achievement unlocked: 500 XP CLUB!") 
    save_data()

def update_data():
    check_achievements()
    save_data()

def create_skill():    
    skill=input("Enter skill name: ")
    if skill=="":
        print("❌Skill name cant be empty!")
        return
    if skill in data["skills"]:
        print("⚠️SKill already exists.")
        return
    
    data["skills"][skill]=0
    update_data()
    print(f"✅{skill} added successfully")
    
#-----------------------
#View skills
#-----------------------
def view_skills():   
    if len(data["skills"])==0:
        print("❌No skills added yet.")
        return
    
    print("\n-------YOUR SKILLS------")
    for skill,xp in data["skills"].items():
        level=xp//100
        print("-----------------------")
        print(f"Skill: {skill}")
        print(f"XP: {xp}")
        print(f"Level: {level}")
        print("------------------------")
    print(f"Total XP: {data['total_xp']}")
    print(f"Study hours: {round(data['total_hours'],2)}")
    print("-----------------------")

def view_achievements():
    print("\n======ACHIEVEMENTS=======")
    if not data["achievements"]:
        print("No achievements unlocked yet.")
        return
    for achievement in data["achievements"]:
        print("🏆",achievement)
#---------------------------
#Study a skill(Automatioc XP)
#---------------------------
def study_skill():
    if len(data["skills"])==0:
        print("❌Please create a skill first.")
        return
    
    skill=input("Enter skill name: ")
    if skill not in data["skills"]:
        print("❌skill not found.")
        return
    try:
        minutes=int(input("How many minutes did you study?"))
        if minutes<0:
            print("❌Study time cant be negative.")
            return
        
        xp=minutes
        old_level=data["skills"][skill]//100
        data["skills"][skill]+=xp
        data["total_xp"]+=xp
        data["total_hours"]+=minutes/60
        new_level=data["skills"][skill]//100
        save_data()
        print(f"\n🎉You studied {minutes} minutes!")
        print(f"🌟XP earned: {xp}")
        print(f"🏆Total XP: {data["skills"][skill]}")
        print(f"🎮Level: {new_level}")
        if new_level > old_level:
            print("\nLEVEL UP!")
            print(f"You reached Level {new_level} in {skill}!")
        check_achievements()
    except ValueError:
        print("❌Please enter a valid number.")

#-------------------------
#       STATISTICS
#-------------------------
def view_stats():
    print("\n=======STATISTICS========")
    if not data["skills"]:
        print("No data available.")
        return
    total_skills=len(data["skills"])
    total_xp=data["total_xp"]
    total_hours=data["total_hours"]
    avg_xp=total_xp/total_skills
    
    most_skill=max(data["skills"],key=data["skills"].get)
    least_skill=min(data["skills"],key=data["skills"].get)
    print(f"Total skills:{total_skills}")
    print(f"Total XP: {total_xp}")
    print(f"Total hours: {round(total_hours,2)}")
    print(f"Avg XP/Skill: {round(avg_xp,2)}")

    print("\n🏅Strongest Skill: ",most_skill)
    print("😞Weakest Skill: ",least_skill)

#-----------------------------
#      MENU UI
#-----------------------------
def show_menu():
    print("\n"+"="*30)
    print("  🎯 SKILLQUEST")
    print("="*30)

    print("1. Create skill")
    print("2. Study skill")
    print("3. View skills")
    print("4. Statistics")
    print("5. Achievements")
    print("6. Exit")



def main():
    
    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()
        if choice=="1":
            create_skill()
        elif choice=="2":
            view_skills()
        elif choice=="3":
            study_skill()
        elif choice=="4":
            view_stats
        elif choice=="5":
            view_achievements()
        elif choice=="6":
            save_data
            print("\nThanks for using SkillQuest!")
            print("See you again!👋")
            break
        else:
            print("Invalid choice.Please try again.")
load_data()
main()