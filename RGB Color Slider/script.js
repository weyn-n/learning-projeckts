const copyButton = document.getElementById("copyButton");

copyButton.addEventListener("click", async () => {
    var red = document.getElementById("red").value;
    var green = document.getElementById("green").value;
    var blue = document.getElementById("blue").value;

    await navigator.clipboard.writeText('rgb(' + red + ',' + green + ',' + blue + ')');

    copyButton.textContent = "Color copied!";

    setTimeout(() => {
        copyButton.textContent = "COPY";
    }, 2000);
})

function colors(){   
    var red = document.getElementById("red").value;
    var green = document.getElementById("green").value;
    var blue = document.getElementById("blue").value;

    document.body.style.backgroundColor = 'rgb(' + red + ',' + green + ',' + blue + ')';
    document.getElementById("output").innerHTML = 'rgb(' + red + ',' + green + ',' + blue + ')';
}