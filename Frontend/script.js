async function load() {
    const response = await fetch("http://127.0.0.1:8000/profile");
    const data = await response.json();

    // Fill in the data
    document.getElementById("user-name").innerText = data.name;
    document.getElementById("user-role").innerText = data.role;
    
    // Fill Skills
    const skillsDiv = document.getElementById("skills-list");
    skillsDiv.innerHTML = data.skills.map(s => `<span class="skill-tag">${s}</span>`).join('');

    // Fill Projects
    const projectsList = document.getElementById("projects-list");
    projectsList.innerHTML = data.projects.map(p => `<li><strong>${p.title}</strong>: ${p.description}</li>`).join('');

    // Show the card and hide the button
    document.getElementById("profile-card").style.display = "block";
    document.getElementById("load-btn").style.display = "none";
}