emergency_types = {1: "Medical", 2: "Fire", 3: "Accident", 4: "Theft", 5: "Other"}

helplines = {
    "Medical": "108",
    "Fire": "101",
    "Accident": "108 / 100",
    "Theft": "100",
    "Other": "112",
}

services = {
    "Medical": "Ambulance",
    "Fire": "Fire Brigade",
    "Accident": "Ambulance / Police",
    "Theft": "Police",
    "Other": "National Emergency Number",
}

colors = {
    "Medical": "#c62828",
    "Fire": "#ef6c00",
    "Accident": "#6a1b9a",
    "Theft": "#283593",
    "Other": "#37474f",
}

levels = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1}

level_colors = {
    "CRITICAL": "#b71c1c",
    "HIGH": "#ef6c00",
    "MEDIUM": "#f9a825",
    "LOW": "#2e7d32",
}

questions = {
    "Medical": [
        "Is the person unconscious or not breathing normally?",
        "Is there heavy bleeding or severe chest pain?",
        "Is the person a child, elderly or pregnant?",
    ],
    "Fire": [
        "Is anyone trapped or injured?",
        "Is the fire spreading fast?",
        "Are there gas cylinders or chemicals nearby?",
    ],
    "Accident": [
        "Is anyone unconscious or badly injured?",
        "Is anyone trapped in a vehicle?",
        "Is there a fuel leak or fire?",
    ],
    "Theft": [
        "Is anyone being threatened or hurt?",
        "Was a weapon involved?",
        "Is the thief still nearby?",
    ],
    "Other": [
        "Is anyone in immediate danger?",
        "Is anyone hurt?",
        "Is the situation getting worse?",
    ],
}

tips = {
    "Medical": [
        "Stay calm and call 108 right away.",
        "Do not move the person if you think there is a head, neck or back injury.",
        "If the person is not breathing and you know CPR, start chest compressions.",
        "Press a clean cloth firmly on any bleeding wound.",
        "Loosen tight clothing and keep the person lying down comfortably.",
        "Do not give food or water to someone who is unconscious.",
        "Stay with the person until the ambulance arrives.",
    ],
    "Fire": [
        "Shout 'Fire' and alert everyone around you.",
        "Leave the building at once and do not use the lift.",
        "Stay low near the floor where there is less smoke.",
        "Touch a closed door with the back of your hand before opening it.",
        "Do not touch electric wires, switches or sockets.",
        "If your clothes catch fire: stop, drop and roll.",
        "Once outside, call 101 and do not go back inside.",
    ],
    "Accident": [
        "Move yourself and others away from traffic to a safe place.",
        "Switch on hazard lights and call 108 and 100.",
        "Do not move injured people unless there is danger of fire.",
        "Press a clean cloth on bleeding wounds.",
        "Do not remove the helmet of an injured rider.",
        "Note the vehicle number and take photos only if it is safe.",
    ],
    "Theft": [
        "Move to a safe place and do not try to fight or chase the thief.",
        "Call the police on 100.",
        "Remember what the thief looked like, what they wore and which way they went.",
        "Do not touch anything at the spot so evidence stays safe.",
        "Block your phone SIM, cards and bank apps if they were stolen.",
        "Inform the hostel warden or security and file a complaint.",
    ],
    "Other": [
        "Call 112, the National Emergency Number.",
        "Stay calm and tell them your exact location first.",
        "Describe the problem clearly and stay on the line.",
        "Move to a safe place away from danger.",
        "Follow the instructions given by the operator.",
        "Inform the warden, security or a trusted person nearby.",
    ],
}
