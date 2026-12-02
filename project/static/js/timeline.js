window.onload = function () {
    console.log("js is up and running");
    
    fetch("/pastUploads")
    .then(function (response) {
        return response.json();
    })
    .then(function (jsonData) {
        console.log(jsonData);
        displayResponse(jsonData["test-response"],jsonData['presigned'])
    });
}

function displayResponse(theResult, signedUrls){
    // document.querySelector("#results").innerHTML = "";
     let back = document.createElement("div");
    back.id = "back";
     document.querySelector("#results-timeline").appendChild(back);
    for (let i = theResult.length-1; i > 0; i--) { 
        let container = document.createElement("div");
        container.classList.add("outer");
        back.appendChild(container);

        let contentContainer = document.createElement("div");
      contentContainer.classList.add("content");
      container.appendChild(contentContainer);

        for (let property in theResult[i]) {
            console.log(property);

            if (property !== "imagePath" && property !== "_id") {
                let para = document.createElement("p");
                para.id = "para"
                para.textContent = "Visitor " + i + ":" + theResult[i][property];
                contentContainer.appendChild(para);
            }
        }

        let img = document.createElement("img");
        img.setAttribute("src", signedUrls[i]);
        container.appendChild(img);
    }
}