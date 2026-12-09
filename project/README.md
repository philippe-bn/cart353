# Concrete Site
### Interactive web experience
Philippe Beauchemin. CART 351 and CART 353. Fall 2026

Link to project: https://concrete-site-xcc1.onrender.com/

---

![](/project/references/documentation_concreteSite_PhilippeBeauchemin/general-view-front-crop.JPG)
![Generate the wall](/project/references/documentation_concreteSite_PhilippeBeauchemin/close-up-title.JPG)
![](/project/references/documentation_concreteSite_PhilippeBeauchemin/general-view-print.JPG)

Visit the virtual site of the wall. The wall is affected by visitors over time. The wall keeps a log of its visitors. Wall memorabilia is made available to visitors through the form of a printout commemorating your visit to the wall. Anyone can come to the concrete site.

## Process and implemented tools

Concrete Site [is deployed on Render - per CART 353 requirements](#dual-course-objectives), on which it is hosted as a web service. Users' session data are handled in [the backend through Flask and Python on MongoDB - per CART 351 requirements](#dual-course-objectives). Concrete image iterations are generated using a modified implementation of the outdated Heeger-Bergen Texture Analysis Synthesis algorithm, a [texture generation algorithm - per CART 353 requirements](#dual-course-objectives). [Images are stored on Cloudflare, implemented for the CART 351 component of my grade](#dual-course-objectives).

## Dual Course Objectives

| CART 351 | CART 353 |
|---------------------------|-----------------------------------|
| TECHNICAL DESCRIPTION    |   PROJECT REQUIREMENTS CHECKLIST |
| The goal of this project is to create a ***COMPLETE FUNCTIONAL FLASK APPLICATION***. You will be implementing both the front end (HTML, CSS, JS) and backend (Flask and Python). Has to have the following features: | Basic requirements: |
|<ul><li>takes **input** from users, saves that input **permanently** to a MongoDB database (cloud hosted).</li><li>retrieves **data** from the MongoDB database (see above), based on at least one query/condition specified by the client.</li><li>is **visually** rich, tantalizing, playful, unexpected, suprising.</li><li>holds the client's **focus and attention** for a good period of time (is engaging)</li><li>**changes over time**... (is a living application) i.e. if I visit it today and tomorrow - when I visit it tomorrow something may have changed...</li><li>allows users to experience some **representation**: using the data that is stored in the json file(s) server side - as well as other data sets if you wish</li></ul> |<ul><li>Runs in the browser on a deployed web page</li><li>Engages with course topics (algorithmic creativity, generative systems, simulation, etc.)</li><li>Features interactivity beyond simple user input (for example, emergent behaviour)</li></ul> |
| DELIVERABLES | GRADING RUBRIC |
| You will be required to complete and hand in the following parts: | Full mark breakdown: |
| <ul><li>**A complete Flask Application** - nicely commented and organized. Make sure that if you seek assistance from a helpful resource -PLEASE CITE IT.</li><li>You **CANNOT host your project live on github**. If you would like to host your project live - you may but you are not required to.</li><li>**A written description** (at least 2 paragraphs/ 500 words) explaining the motivations, intentions, references, resources, expected outcomes for the project.</li><li>Remember, this is a Fine Arts class - the intention and motivations need not be conventional, serious etc.</li><li>**A written analyis** (at least 4 paragraphs/ 1000 words) explaining the **features, evolution, experiments**.</li><li>Provide at least **5 screen grabs** of the running program.</li></ul> | Concept & Critical Engagement (25 points) <ul><li>Originality of the idea, clarity of intent, engagement with computational art history and course themes, and critical framing.</li></ul> Algorithmic Implementation & Technical Quality (20 points) <ul><li>Stability, functionality, and quality of the live application. Sophistication of the algorithmic approach, evidence of iteration and debugging, and appropriate use of creative coding frameworks.</li></ul> Interactivity and/or Emergence (25 points) <ul><li>The depth of interactivity or the degree to which the project exhibits emergent behaviour, and the meaningfulness of user engagement.</li></ul> Aesthetics & Experiential Quality (20 points) <ul><li>Visual, auditory, and interactive design; the overall quality of the experience itself; and the intentionality of aesthetic choices.</li></ul> Final Presentation (10 points) <ul><li>Clarity, organization, ability to articulate the project's concept and process, and responsiveness to feedback.</li><ul> |
| |As per the journal requirement, the log of my project progress is available [here](/project/journal.md). |

## Additional Features

Receipt             |  Receipt Texture
:-------------------------:|:-------------------------:
![Receipt](/project/references/receipt.webp)  |  ![Receipt-texture](/project/references/receipt-texture.webp)

## Attributions

- This project uses Flask, Python, JavaScript, HTML5 and CSS, and relies on various package dependencies [see requirements.txt](/project/requirements.txt). 
- The [IPwhois API](https://ipwhois.io/) is accessed.
- I collaborated with [Émile Bédard](https://github.com/EmileBedard) for the logic and process of thermal label printing. He also provided the documentation pictures. 
- The counter function is by MikeTGW, found on [stack overflow](https://stackoverflow.com/a/29733650) License - CC BY-SA 3.0
- I was heavily inspired by Skyla and Abhi's *What's the worst that could happen with your data?*, the code for which is accessible [here](https://github.com/BrownEyeGirl/cart351/tree/main/mini_project_1) and live [here](https://mini-project-1-flask-app.onrender.com/).
- I was also heavily guided by Sabine Rosenberg's [*testRender* repository](https://github.com/anomalse/testRender/tree/mongoTest) mongoTest branch.
- Read Me formatting inspired by Émile Bédard and EpicDavi on [stack overflow](https://stackoverflow.com/a/24320279) License - CC BY-SA 4.0

## License

> This project is licensed under a Creative Commons Attribution ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en)) license with the exception of libraries and other components with their own licenses.