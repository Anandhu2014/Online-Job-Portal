const hamburger = document.getElementById('hamburger');
        const menu = document.getElementById('menu');

        hamburger.onclick = () => {
            menu.classList.toggle('active');
        }

 function searchJob() {
            let query = document.getElementById("jobSearch").value;
            if (query.trim() === "") {
                alert("Please enter a job title to search!");
                return;
            }
            alert("Searching for: " + query);
        }


function togglePopup(event) {
    event.preventDefault(); 
    const popup = document.getElementById("popup");
    popup.style.display = popup.style.display === "block" ? "none" : "block";
}

// Hide popup when clicking outside
document.addEventListener("click", function(event) {
    const popup = document.getElementById("popup");
    const loginBtn = document.querySelector(".login");

    if (!popup.contains(event.target) && !loginBtn.contains(event.target)) {
        popup.style.display = "none";
    }
});

