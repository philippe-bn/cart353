# Concrete Site
### Interactive web experience
Philippe Beauchemin. CART 351 and CART 353. Fall 2026

Link to project: https://concrete-site-xcc1.onrender.com/

---

![](/project/references/documentation_concreteSite_PhilippeBeauchemin/general-view-front-crop.JPG)
![Generate the wall](/project/references/documentation_concreteSite_PhilippeBeauchemin/close-up-title.JPG)
![](/project/references/documentation_concreteSite_PhilippeBeauchemin/general-view-print.JPG)

Visit the virtual site of the wall. The wall is affected by visitors over time. The wall keeps a log of its visitors. Wall memorabilia is made available to visitors through the form of a printout commemorating your visit to the wall. Anyone can come to the concrete site.

## Process and Implemented Tools

Concrete Site [is deployed on Render - per CART 353 requirements](#dual-course-objectives), on which it is hosted as a web service. Users' session data are handled in [the backend through Flask and Python on MongoDB - per CART 351 requirements](#dual-course-objectives). Concrete image iterations are generated using a modified implementation of the outdated Heeger-Bergen Texture Analysis Synthesis algorithm, a [texture generation algorithm - a CART 353 course topic](#dual-course-objectives). Images are stored on [Cloudflare, implemented for the CART 351 component of my grade](#dual-course-objectives).

## Dual Course Objectives

| CART 351                  | CART 353                          |
|---------------------------|-----------------------------------|
| TECHNICAL DESCRIPTION     |   PROJECT REQUIREMENTS CHECKLIST  |
| The goal of this project is to create a ***COMPLETE FUNCTIONAL FLASK APPLICATION***. You will be implementing both the front end (HTML, CSS, JS) and backend (Flask and Python). Has to have the following features: | Basic requirements: |
| <ul><li>takes **input** from users, saves that input **permanently** to a MongoDB database (cloud hosted).</li><li>retrieves **data** from the MongoDB database (see above), based on at least one query/condition specified by the client.</li><li>is **visually** rich, tantalizing, playful, unexpected, suprising.</li><li>holds the client's **focus and attention** for a good period of time (is engaging)</li><li>**changes over time**... (is a living application) i.e. if I visit it today and tomorrow - when I visit it tomorrow something may have changed...</li><li>allows users to experience some **representation**: using the data that is stored in the json file(s) server side - as well as other data sets if you wish</li></ul> |<ul><li>Runs in the browser on a deployed web page</li><li>Engages with course topics (algorithmic creativity, generative systems, simulation, etc.)</li><li>Features interactivity beyond simple user input (for example, emergent behaviour)</li></ul> |
| DELIVERABLES              | GRADING RUBRIC                    |
| You will be required to complete and hand in the following parts: | Full mark breakdown: |
| <ul><li>**A complete Flask Application** - nicely commented and organized. Make sure that if you seek assistance from a helpful resource -PLEASE CITE IT.</li><li>You **CANNOT host your project live on github**. If you would like to host your project live - you may but you are not required to.</li><li>**A written description** (at least 2 paragraphs/ 500 words) explaining the motivations, intentions, references, resources, expected outcomes for the project.</li><li>Remember, this is a Fine Arts class - the intention and motivations need not be conventional, serious etc.</li><li>**A written analyis** (at least 4 paragraphs/ 1000 words) explaining the **features, evolution, experiments**.</li><li>Provide at least **5 screen grabs** of the running program.</li></ul> | Concept & Critical Engagement (25 points) <ul><li>Originality of the idea, clarity of intent, engagement with computational art history and course themes, and critical framing.</li></ul> Algorithmic Implementation & Technical Quality (20 points) <ul><li>Stability, functionality, and quality of the live application. Sophistication of the algorithmic approach, evidence of iteration and debugging, and appropriate use of creative coding frameworks.</li></ul> Interactivity and/or Emergence (25 points) <ul><li>The depth of interactivity or the degree to which the project exhibits emergent behaviour, and the meaningfulness of user engagement.</li></ul> Aesthetics & Experiential Quality (20 points) <ul><li>Visual, auditory, and interactive design; the overall quality of the experience itself; and the intentionality of aesthetic choices.</li></ul> Final Presentation (10 points) <ul><li>Clarity, organization, ability to articulate the project's concept and process, and responsiveness to feedback.</li><ul> |
|                           | As per the journal requirement, the log of my project progress is available [here](/project/journal.md). |

## Project Proposal and Work-in-Progress Presentation
For the [CART 353 requirement](#dual-course-objectives).

Find my Project Proposal documents [here](/project/proposal/). Find my WIP Presentation [here](/project/wip-presentation/).

## Emergence
For the [CART 353 requirement](#dual-course-objectives).

My project presents an emergent quality, evidenced when looking at 100 iterations side by side or sequentially:

![](/project/references/100iters.png)
![](/project/references/sequence0-100.gif)

## Description
For the [CART 351 requirement](#dual-course-objectives).

When I started the ideation process for this project, I was thinking about it only through the scope of *Creative Computation III* (CART 353). I wanted to push myself, to create something artistically mature, that meaningfully engaged with contemporary issues and the context of contemporary art in which it would belong. Very quickly, I realized that this was an ambitious goal: and when it became clearly established that the final project for 353 needed to run in a browser, I decided I would take a risk and try to merge two classes' work into one project. This was a scary decision for me, as someone who works well within clear frames, and makes calculated decisions for what each skill I wish to improve and demonstrate represents for my future in art. Early on, I spoke to both of my professors who agreed to have me work on the project as a joint project. I drew from my fascination with systems art and a wish to create something with a material presence (after a year of fully digital CART projects), and came up with the idea to create a site that would produce a print of some sort. I was moved by a [2018 work by Adam Basanta](https://adambasanta.com/allwedeverneed.php) - a mentor and a previous professor of mine - a mixed media installation titled *All We’d Ever Need Is One Another*, in which two scanners entered a feedback loop in which the output image was modified by an automated system, as well as analyzed by a ML algorithm to evaluate its "value" as art before printing it on a large printer. I found the work to be an intriguing system, even without the ML component: all the parts of the system operated in the open, except for the post-processing of the image by the algorithm, and its output was these beautifully material prints that ultimately became collected and sold as works of their own. 

I believe this was at the core of his piece: the system is an art-producing machine, and its emergent quality is present even before the image is handed off to a ML algorithm, in the creation of a feedback process (of light), the misuse of technological objects with limited affordances, and the black box quality of the image modification algorithm (which I believe only acts upon the colours of the scanned images). Basanta offers a critique of contemporary cultural production, institutions and authorship in the age of AI. I wanted to emulate something like this in my project, leveraging an algorithm for the same purpose: offering a critique of material and immaterial (data) extraction in surveillance capitalism and a reflection on digital spaces. The critique I offer is inherently tied to my medium and its affordances: websites are digital spaces, and are locations in which the extraction of data takes place.

## Analysis
For the [CART 351 requirement](#dual-course-objectives).

In its final state, I presented *Concrete Site* as an installation, but it is at its core an interactive web experience. It is accessible on the web for *anyone* and *everyone*. For me, this universal accessibility was a core design consideration in my process with this site. With minimalist/brutalist aesthetics, the "one size fits all" philosophy is rendered visible in its most raw, honest, state. I wanted to experiment with this concept: we understand this aesthetic in the context of architecture, physical infrastructure built for long-term use, for handling and sustaining humans on a large scale in physical spaces, but how can this be translated into digital space? There are a few clear parallels there for me: the web is an infrastructure, built for the same scale of human interaction, and it is also a space. From this understanding, I aim to breach the divide between the two worlds: digital interactions trigger physical actions and physical interactions trigger digital actions. A finger pressing down on a touchpad imprints its data on the site, which generates an image in an instant; in turn, the site triggers a print out in the physical world. The user - the visitor of this digital space - becomes an actor, in a process only triggered by a *click*. No consent is given: just as our data becomes extracted on every site we visit, sold to third parties and sent across the world to other physical spaces. *Concrete Site* is a flattened representation of the process of extraction: data is sent to American databases and cloud storage, then returned to the virtual site of the "wall" as an attachment to an image. *Concrete Site* is **polysemic** and this is why I chose this name: **concrete**, a rough, raw, matter, "beton brut", the material of brutalism, but also **concrete**, the visible, the real, the tangible, and **site**, a spatial location for a structure, but also **site**, the internet adress where information is extracted and transmitted.

The frontend architectural design of my website is designed with brutalism in mind: white backgrounds, boxes, a geometric font, following the moodboard I had created in my [project proposal presentation for 353](/project/proposal/). The backend is much more complex, and this is where the website recreates the same data extraction process as any other surveillance capitalism website: Flask allows for the storing of users' data in sessions and can make calls to APIs such as the IP lookup API I used, MongoDB stores the extracted session data and Cloudflare stores the generated images associated to each user accessing the site. MongoDB and Cloudflare operate on servers in the United States: users' data is sent there and returned onto the page when requested. For a long period of the development of my project, I wanted this data to have a purpose, some sort of direct effect on the image displayed on the page, so that when the image enters the feedback loop I set up for future generated iterations, the image would compound the effects of its visitors. This would require me tying the data to a parameter of the image, but this outdated texture generation algorithm only seemed to have two meaningful parameters: the input image and the number of iterations to run it through the algorithm. Changing the number of iterations changed the duration the algorithm took to run in drastic ways: to see a strong visual difference between one number and another, this number required decuplating (from 10 to 100 iterations). This quadrupled the execution time (from 2.5s to 10s), which was not an option for me when it already took almost 8 seconds to generate, save as a buffer, save the buffer to Cloudflare, retrieve the buffer, and display the buffer as an image on the page. There would have to be another transformation to the image: perhaps overlaying another image on top of it, a colour, a drawing. Perhaps there the piece would have been about graffiti, I thought. Or more clearly about deterioration, contamination, perhaps be ecopessimistic - say something about how human existence inherently pollutes. This would have fit my project, but ended up feeling like a distraction to the main infrastructure I wanted to implement. The simple act of running the same image through a feedback process with increasing noise every time it was put through the algorithm would lead to a visual change over time: I experimented with this by running the algorithm almost 80 times (80*10 iterations), and there was a noticeable change when scrolling past the iterations. This was the goal of implementing a timeline: through this scrolling, individual visitors' iterations blend into a timelapse of the wall's existence.

There, I encountered an issue: the "count" variable broke when others would access my site. Because I had spent so much time working on it on my own computer, and debugging in my live server, then later debugging on Render, I had not realized that due to the count not being saved on MongoDB it was resetting when I reopened the page. It might have looked like it was displaying fine on the timeline page: each visitor had the right number next to their name, but it wasn't the counter, it was "i", counting how many images it was displaying on the page. This meant some of these were repeats of the same image, effectively breaking the desired effect of seeing change through scrolling past iterations.This led me to the conclusion that the count variable had to be stored on MongoDB. There I could read it and modify it. Once this was implemented, the feedback loop effectively kicked in. With this, I was able to generate 100 iterations and "prove" the emergent quality of the system.

## Additional Features

An outcome of my project I did not foresee was the aesthetic effect of the broken state of the secondhand thermal printer I bought on Facebook Marketplace, a state I did not know it would be in when I purchased it. It produced these striated marks on the prints, which up-close I found affected the texture in a very interesting way.

![](/project/references/documentation_concreteSite_PhilippeBeauchemin/close-up-receipt-floor.JPG)

Receipt             |  Receipt Texture
:-------------------------:|:-------------------------:
![Receipt](/project/references/receipt.webp)  |  ![Receipt-texture](/project/references/receipt-texture.webp)

## Attributions

- This project uses Flask, Python, JavaScript, HTML5 and CSS, and relies on various package dependencies [see requirements.txt](/project/requirements.txt). 
- The [IPwhois API](https://ipwhois.io/) is accessed.
- I collaborated with [Émile Bédard](https://github.com/EmileBedard) for the logic and process of thermal label printing. He also provided the documentation pictures.
- I was heavily inspired by Skyla and Abhi's *What's the worst that could happen with your data?*, the code for which is accessible [here](https://github.com/BrownEyeGirl/cart351/tree/main/mini_project_1) and live [here](https://mini-project-1-flask-app.onrender.com/).
- I was also heavily guided by Sabine Rosenberg's [*testRender* repository](https://github.com/anomalse/testRender/tree/mongoTest) mongoTest branch.
- Read Me formatting inspired by Émile Bédard and EpicDavi on [stack overflow](https://stackoverflow.com/a/24320279) License - CC BY-SA 4.0

![](/project/references/documentation_concreteSite_PhilippeBeauchemin/close-up-print.JPG)

## License

> This project is licensed under a Creative Commons Attribution ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en)) license with the exception of libraries and other components with their own licenses.