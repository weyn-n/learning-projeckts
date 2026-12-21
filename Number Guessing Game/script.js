var msg1 = document.getElementById("message1");
var msg2 = document.getElementById("message2");
var msg3 = document.getElementById("message3");
var guessButton = document.getElementById("guessButton");
var gameOver = false;

var answer = Math.floor(Math.random()*100) + 1;
var noOfGuesses = 0;
var GuessedNums = [];

function play(){

    if(gameOver === true){
        noOfGuesses = 0;
        GuessedNums = [];
        answer = Math.floor(Math.random() * 100) + 1;
        msg1.textContent = "No. Of Guesses: 0";
        msg2.textContent = "Guessed Numbers are: None";
        msg3.textContent = "";
        guessButton.textContent = "GUESS";
        guess.value = "";
        gameOver = false;   
    }

    else{
        var userGuess = Number(document.getElementById("guess").value);
    
        if(userGuess < 1 || userGuess >  100){  
            alert("Please entry a number between 1 and 100");
        }
        else{
            GuessedNums.push(userGuess);
            noOfGuesses += 1;

            if(userGuess < answer){
                msg1.textContent = "Your guess is too low";
                msg2.textContent = "No. Of guesses: " + noOfGuesses;
                msg3.textContent = "Guessed numbers are: " + GuessedNums;
            }
            else if(userGuess > answer){
                msg1.textContent = "Your guess is too high";
                msg2.textContent = "No. Of guesses: " + noOfGuesses;
                msg3.textContent = "Guessed numbers are: " + GuessedNums;
            }
            else if(userGuess === answer){
                msg1.textContent = "You won!";
                msg2.textContent = "The number was: " + answer;
                msg3.textContent = "You guessed it in " + noOfGuesses + " guesses";
                guessButton.textContent = "Restart";
                gameOver = true;
            }
        }
    }
}