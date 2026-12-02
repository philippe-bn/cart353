window.onload = function () {
    console.log("js is up and running");
    
    fetch("/pastUploads")
    .then(function (response) {
        return response.json();
    })
    .then(function (jsonData) {
        console.log(jsonData);
        displayResponse(jsonData["test-response"],jsonData['presigned']);        
    })
}

function displayResponse(theResult, signedUrls){
    // document.querySelector("#results").innerHTML = "";
     let back = document.createElement("div");
    back.id = "back";
    document.querySelector("#results").appendChild(back);
    
    // for (let i = 0; i < theResult.length; i++) { 
        let container = document.createElement("div");
        container.classList.add("outer");
        container.id = "container";
        back.appendChild(container);
        
        let img = document.createElement("img");
        img.id = "the_image"
        img.setAttribute("src", signedUrls[theResult.length-1]); // only the last one
        img.setAttribute("width", 400)
        img.setAttribute("height", 400)
        
        container.appendChild(img);        
    // }

    printResult(img)
    checkOverlay()
}

function printResult(img){
    img.addEventListener("load", () => { window.print()})
}

function checkOverlay(){
    document.querySelector("#the_image").addEventListener('click', displayInfo)
}

function displayInfo(){
    // console.log("mouse is over image")
    const overlayInfo = document.querySelector("#info-collect");
    // overlayInfo.classList.add('showing');
    document.querySelector("#back").appendChild(overlayInfo);
    document.querySelector("#info-collect").style.display="block"

    document.querySelector("#the_image").removeEventListener('click', displayInfo)
    document.querySelector("#the_image").addEventListener('click', hideInfo)
}

function hideInfo(){
        // console.log("mouse is not over image")
    // const overlayInfo = document.querySelector("#info-collect");
    // overlayInfo.classList.remove('showing');
        document.querySelector("#info-collect").style.display="none"

        document.querySelector("#the_image").removeEventListener('click', hideInfo)
        document.querySelector("#the_image").addEventListener('click', displayInfo)
}

// send an event to flask; flask adds one to this visitor's session counter
async function log(event) {
    await fetch("/log", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ event: event }),
        keepalive: true
    });
}

// count clicks
addEventListener("click", () => log("clicks"));

// count tab leaves
addEventListener("visibilitychange", () => {
    if (document.hidden) log("tab_leaves");
});

// Refresh the visitor's location and network details on every page load.
(async () => {
    const d = await (await fetch("https://ipwho.is/")).json();
    await fetch("/location", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            city: d.city,
            region: d.region,
            org: d.connection?.org
        })
    });
})();