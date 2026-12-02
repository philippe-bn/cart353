window.onload = function (){
    document.querySelector("#btn").addEventListener('click', loadingPage)
}

function loadingPage() {
    document.querySelector("#btn").innerHTML = "<i>Wall is generating...</i>"
}