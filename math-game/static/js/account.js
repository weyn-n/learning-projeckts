var delModal = document.getElementById("delModal"); 
var openDelModal = document.getElementById("openDelModal"); 
var closeDelModal = document.getElementById("closeDelModal"); 

openDelModal.onclick = function() {
    delModal.style.display = "flex";
}

closeDelModal.onclick = function() {
    delModal.style.display = "none";
}