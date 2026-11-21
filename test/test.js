// Step 1: Ask for the number of participants
const n = Number(prompt("Enter the number of participants:"));

// Step 2: Create an empty array
const participants = [];

// Step 3: Ask for each participant's name
for (let i = 0; i < n; i++) {
    const name = prompt("Enter participant " + (i + 1) + ":");
    participants.push(name);
}

// Step 4: Sort the names alphabetically
participants.sort((a, b) => a.localeCompare(b));

// Step 5: Find the ordered list in HTML
const list = document.querySelector("#participants");

// Step 6: Display the names
for (let i = 0; i < participants.length; i++) {
    const li = document.createElement("li");
    li.textContent = participants[i];
    list.appendChild(li);
}