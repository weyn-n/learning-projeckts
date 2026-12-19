document.querySelector('#push').onclick = function(){
    if(document.querySelector('#newtask input').value.trim().length == 0){
        alert("Please Entry a Task")
    }
};