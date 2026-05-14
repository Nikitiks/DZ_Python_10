document.addEventListener("DOMContentLoaded", () =>{
    const addBtn = document.getElementById("addParticipant")
    const divParticipants = document.getElementById("participants")

    addBtn.addEventListener("click", (e)=>{
        e.preventDefault();
        const input = document.createElement("input");
        input.type = "email";
        input.name = "participants_field";
        input.className = "validate";

        const label = document.createElement("label");
        label.textContent = "Participant email";

        const wrapper = document.createElement("div");
        wrapper.classList.add("input-field", "col", "s12");
        wrapper.appendChild(input);
        wrapper.appendChild(label);

        divParticipants.appendChild(wrapper);
    })

})
