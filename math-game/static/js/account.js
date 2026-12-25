var modal = document.getElementById("modal"); 
var openModal = document.getElementById("openModal"); 
var closeModal = document.getElementById("closeModal"); 

openModal.onclick = function() {
    modal.style.display = "flex";
}

closeModal.onclick = function() {
    modal.style.display = "none";
}