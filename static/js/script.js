/* ---------------------------
E-HOSPITALITY MAIN JS
----------------------------*/

document.addEventListener("DOMContentLoaded", function () {

    console.log("E-Hospitality System Loaded Successfully");

    highlightActiveNav();
    autoHideAlerts();
    animateCards();

});


/* ---------------------------
CONFIRM APPOINTMENT CANCEL
----------------------------*/

function confirmCancel() {

    return confirm("Are you sure you want to cancel this appointment?");

}


/* ---------------------------
FORM VALIDATION
----------------------------*/

function validateAppointmentForm() {

    let date = document.getElementById("id_date");
    let time = document.getElementById("id_time");

    if (date && date.value === "") {

        alert("Please select appointment date");
        return false;

    }

    if (time && time.value === "") {

        alert("Please select appointment time");
        return false;

    }

    return true;

}


/* ---------------------------
SUCCESS MESSAGE
----------------------------*/

function showSuccess(message) {

    let alertBox = document.createElement("div");

    alertBox.className = "alert alert-success alert-dismissible fade show";
    alertBox.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    document.body.prepend(alertBox);

}


/* ---------------------------
AUTO HIDE ALERTS
----------------------------*/

function autoHideAlerts(){

    let alerts = document.querySelectorAll(".alert");

    alerts.forEach(function(alert){

        setTimeout(function(){

            alert.style.display="none";

        },4000);

    });

}


/* ---------------------------
NAVBAR ACTIVE LINK
----------------------------*/

function highlightActiveNav(){

    let links = document.querySelectorAll(".navbar a");

    links.forEach(function(link){

        if(link.href === window.location.href){

            link.classList.add("active");

        }

    });

}


/* ---------------------------
CARD ANIMATION
----------------------------*/

function animateCards(){

    let cards = document.querySelectorAll(".card");

    cards.forEach(function(card,index){

        card.style.opacity = "0";

        setTimeout(function(){

            card.style.transition = "0.5s";
            card.style.opacity = "1";

        },200 * index);

    });

}


/* ---------------------------
SEARCH FILTER (ADMIN)
----------------------------*/

function filterTable(){

    let input = document.getElementById("searchInput");
    let filter = input.value.toLowerCase();
    let rows = document.querySelectorAll("table tr");

    rows.forEach(function(row){

        let text = row.innerText.toLowerCase();

        if(text.includes(filter)){

            row.style.display="";

        }
        else{

            row.style.display="none";

        }

    });

}