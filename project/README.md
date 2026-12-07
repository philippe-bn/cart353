# Concrete Site
### Interactive web experience
Philippe Beauchemin. CART 351 and CART 353. Fall 2026

Link to project: https://concrete-site-xcc1.onrender.com/

---

Visit the virtual site of the wall. The wall is affected by visitors over time. The wall keeps a log of its visitors. Wall memorabilia is made available to visitors through the form of a printout commemorating your visit to the wall. Anyone can come to the concrete site.

## Process and implemented tools

Concrete Site runs on Render, on which it is hosted as a web service. Users' session data are stored through Flask on MongoDB. Concrete image iterations are generated using a modified implementation of the outdated Heeger-Bergen Texture Analysis Synthesis algorithm. Images are stored on Cloudflare.

## Image of the Experience:

![Screenshot](/project/references/title.png)

## Attributions

- This project uses Flask, Python, Javascript, Html5 and css, and relies on various package dependencies [see requirements.txt](/project/requirements.txt). 
- The IPwhois API is accessed.
- The image is a screenshot of the *title* page
- I collaborated with [Émile Bédard](https://github.com/EmileBedard) for the logic and process of thermal label printing 
- The counter function is by MikeTGW, found on [stack overflow](https://stackoverflow.com/a/29733650) License - CC BY-SA 3.0
- I was heavily inspired by Skyla and Abhi's *What's the worst that could happen with your data?*, the code for which is accessible [here](https://github.com/BrownEyeGirl/cart351/tree/main/mini_project_1) and live [here](https://mini-project-1-flask-app.onrender.com/).
- I was also heavily guided by Sabine Rosenberg's [*testRender* repository](https://github.com/anomalse/testRender/tree/mongoTest) mongoTest branch.
- Read Me formatting inspired by Émile Bédard and EpicDavi on [stack overflow](https://stackoverflow.com/a/24320279) License - CC BY-SA 4.0

## Read more

A log of my project progress is available [here](/project/journal.md).

Receipt             |  Receipt Texture
:-------------------------:|:-------------------------:
![Receipt](/project/references/receipt.webp)  |  ![Receipt-texture](/project/references/receipt-texture.webp)

## License

> This project is licensed under a Creative Commons Attribution ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en)) license with the exception of libraries and other components with their own licenses.

