function calculate(){
    var bmi;
    var result = document.getElementById("result");

    var height = parseInt(document.getElementById("height").value);
    document.getElementById("height-val").textContent = height + " cm";

    var weight = parseInt(document.getElementById("weight").value);
    document.getElementById("weight-val").textContent = weight + " kg";

    bmi = (weight / Math.pow( (height / 100), 2 )).toFixed(1);
    result .textContent = bmi;

    if(bmi < 18.5){
        category = "Underweight";
    }
    else if(bmi >= 18.5 && bmi <= 24.9){
        category = "Normal weight";
    }
    else if(bmi >= 25 && bmi <= 29.9){
        category = "Overweight";
    }
    else{
        category = "Obese";
    }

    document.getElementById("category").textContent = category
}