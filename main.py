from pyscript import document


class futureprof:

    # Initialize attributes for each classmate
    def __init__(self, name, section, profession):
        self.name = name
        self.section = section
        self.profession = profession

    # Returns a formatted introduction string
    def introduce(self):
        return f"👋 Hello, my name is {self.name} from Grade 10 {self.section}. My favorite game is {self.profession}."



classmates = [
    futureprof("Luis", "Sapphire", "Ultrakill"),
    futureprof("Kleiser", "Sapphire", "Valorant"),
    futureprof("Enzo", "Sapphire", "Minecraft"),
    futureprof("Javier", "Sapphire", "Deep Rock Galactic"),
    futureprof("Cade", "Sapphire", "Pixel Gun 3D")
]



def add_classmate_js(event):
    user = document.getElementById("name").value
    profession = document.getElementById("game").value
    section = "Sapphire"

    # Create new object and store it in list
    new_classmate = futureprof(user, section, profession)
    classmates.append(new_classmate)

    # Show success message in a notification element
    notif = document.getElementById("notif")
    if notif is None:
        notif = document.createElement("div")
        notif.id = "notif"
        notif.style.marginTop = "10px"
        notif.style.padding = "10px"
        notif.style.borderRadius = "6px"
        notif.style.backgroundColor = "#d4edda"
        notif.style.color = "#155724"
        list_container = document.getElementById("list-container")
        list_container.parentElement.insertBefore(notif, list_container)

    notif.innerHTML = "✅ Classmate added successfully!"



def render_list(event):
    output = ""

    # Loop through all classmates and display introductions
    for classmate in classmates:
        output += f"""
        <div style="
            padding: 10px;
            margin-bottom: 10px;
            border-left: 4px solid #ffd700;
            background: rgba(255,255,255,0.08);
            border-radius: 10px;
        ">
            {classmate.introduce()}
        </div>
        """

    document.getElementById("list-container").innerHTML = output