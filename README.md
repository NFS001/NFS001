<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/hero-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/motion/hero-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/hero.png">
  <img width="100%" src="assets/motion/hero.gif" alt="Nafis Uddin Chowdhury. From circuits to software to intelligence. Final-year CSE student at BRAC University, Bangladesh.">
</picture>

[LenDen](#user-content-lenden)&ensp;[Hardware](#user-content-built-beyond-the-screen)&ensp;[NLP results](#user-content-news-headline-classification)&ensp;[Thesis](#user-content-current-research)

I'm Nafis, a final-year Computer Science and Engineering student at BRAC University. My journey began with circuits and hardware systems and has grown into building and deploying software, exploring machine learning, and researching how large language models identify and repair software bugs. I'm working toward AI engineering, with a focus on building systems that are useful, reliable and thoughtfully engineered.

## My engineering journey

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/journey-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/motion/journey-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/journey.png">
  <img width="100%" src="assets/motion/journey.gif" alt="My learning path from electronics and digital logic through programming, systems, full-stack deployment, ML and NLP to LLM interpretability research.">
</picture>

## Engineering toolkit

Expand a category to see where I used these tools.

<details>
<summary><picture><img src="assets/icons/python.svg" alt="" height="20" width="20"></picture> <picture><img src="assets/icons/tensorflow.svg" alt="" height="20" width="20"></picture> &nbsp;<strong>AI &amp; ML</strong> · Python, scikit-learn, TensorFlow, NLP, evaluation</summary>

[Headline comparison](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification) · [Classification, clustering and ROC-AUC](https://github.com/NFS001/student_performance_prediction/blob/main/CSE422_Project.ipynb)

</details>

<details>
<summary><picture><img src="assets/icons/react.svg" alt="" height="20" width="20"></picture> <picture><img src="assets/icons/fastapi.svg" alt="" height="20" width="20"></picture> &nbsp;<strong>Full-stack</strong> · React, TypeScript, FastAPI, Node.js, Express, Tailwind CSS</summary>

[LenDen frontend and API](https://github.com/NFS001/LenDen) · [InternPrangon client and server](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps)

</details>

<details>
<summary><picture><img src="assets/icons/postgresql.svg" alt="" height="20" width="20"></picture> <picture><img src="assets/icons/mongodb.svg" alt="" height="20" width="20"></picture> &nbsp;<strong>Databases &amp; systems</strong> · PostgreSQL, MongoDB, SQL, C, database design</summary>

[LenDen transactions](https://github.com/NFS001/LenDen) · [InternPrangon documents](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps) · [UniPulse schema](https://github.com/NFS001/UNIPULSE/blob/main/setup_db.sql) · [MiniVSFS builder](https://github.com/NFS001/MiniVSFS/blob/main/mkfs_builder.c)

</details>

<details>
<summary><picture><img src="assets/icons/git.svg" alt="" height="20" width="20"></picture> <picture><img src="assets/icons/playwright.svg" alt="" height="20" width="20"></picture> &nbsp;<strong>Developer tools</strong> · Git, GitHub, Postman, pytest, Playwright, Vercel</summary>

[LenDen browser tests](https://github.com/NFS001/LenDen/tree/main/frontend/e2e) · [InternPrangon API checks](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps) · [Vercel deployment](https://internprangon.vercel.app/). I’ve used OpenAI Codex, Claude Code and Google Antigravity for AI-assisted development.

</details>

<details>
<summary><picture><img src="assets/icons/arduino.svg" alt="" height="20" width="20"></picture> <picture><img src="assets/icons/cplusplus.svg" alt="" height="20" width="20"></picture> &nbsp;<strong>Electronics</strong> · Arduino, C++, sensors, digital logic, circuit design</summary>

[Smart Bin sensor and servo wiring](assets/source/bin-wiring.jpg) · [Thermometer signal path](assets/source/meter-wiring.jpg)

</details>

## LenDen

**I led frontend development for LenDen**, a bilingual procurement platform for Bangladeshi grocery shops. Shopkeepers can order from multiple suppliers in Bangla or English. I also helped reconcile stock and invoices when deliveries came up short, and tested the inventory and returns workflows.

[Live demo](https://lenden-xi.vercel.app/) · [Source code](https://github.com/NFS001/LenDen)  
React · TypeScript · FastAPI · PostgreSQL

<a href="assets/source/cart.jpg">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/source/cart.jpg">
    <source media="(max-width: 600px)" srcset="assets/motion/lenden-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/lenden.png">
    <img width="100%" src="assets/motion/lenden.gif" alt="Demo screenshots show a reorder, two suppliers in one checkout, a delivery route and a confirmed receipt.">
  </picture>
</a>

*Walkthrough assembled from demo screens.* Online payments and supplier settlements are simulated.

<details>
<summary>Inspect the order workflow</summary>

[Reorder suggestion](assets/source/stock.jpg) → [Two-supplier cart](assets/source/cart.jpg) → [Delivery route](assets/source/route.jpg) → [Confirmed receipt](assets/source/receipt.jpg)

</details>

## Built beyond the screen

These two team projects show how I’ve worked with sensors, from Arduino control to discrete logic. The animations trace the steps using photos and wiring diagrams from our reports.

### Touchless wet/dry smart bin

Our four-person team built a **touchless bin that separates wet and dry waste**. A moisture sensor tells the Arduino which way to tilt the sorting tray. Two ultrasonic sensors measure how full the compartments are.

<a href="assets/source/bin.jpg">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/bin-mobile.png">
    <source media="(max-width: 600px)" srcset="assets/motion/bin-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/bin.png">
    <img width="100%" src="assets/motion/bin.gif" alt="Smart bin prototype and Arduino wiring from the team report.">
  </picture>
</a>

[Prototype photo](assets/source/bin.jpg) · [Wiring diagram](assets/source/bin-wiring.jpg)

*Built with Hrithik Dev, Ramisha Hossain and Nahid Hassan Lemon.*

### 4-bit flash ADC thermometer

Moshee-Ur Rahman and I built a thermometer **without a microcontroller**. We amplified the LM35 sensor signal and compared it with a set of reference voltages. Digital logic converts the 4-bit reading into two decimal digits.

<a href="assets/source/meter.jpg">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/meter-mobile.png">
    <source media="(max-width: 600px)" srcset="assets/motion/meter-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/meter.png">
    <img width="100%" src="assets/motion/meter.gif" alt="Breadboard thermometer and flash ADC circuit from the team report.">
  </picture>
</a>

[Prototype photo](assets/source/meter.jpg) · [Circuit diagram](assets/source/meter-wiring.jpg)

## Machine learning and NLP

### News headline classification

I prepared the model comparison and figures for a study with Moshee-Ur Rahman. We tested **eight models and three preprocessing strategies** on news headlines. Our best BiLSTM reached **92.13% accuracy and 92.12% macro-F1** on 12,000 held-out examples.

[Team repository](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification) · [Experiment](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification/blob/main/Optimum%20Preprocessing.ipynb)  
Python · TensorFlow · NLP

<a href="assets/stills/headlines.png">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/headlines-mobile.png">
    <source media="(max-width: 600px)" srcset="assets/motion/headlines-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/headlines.png">
    <img width="100%" src="assets/motion/headlines.gif" alt="BiLSTM test accuracy was 91.32% without preprocessing, 92.13% with optimum preprocessing and 91.57% with extreme preprocessing.">
  </picture>
</a>

[Full comparison](assets/stills/headlines.png) · [Results CSV](assets/source/headlines.csv)

### Student performance prediction

I compared three pass/fail classifiers, using SMOTE only on the training data. Logistic regression got **72 of 79 cases right** on a single test split (**91.14% accuracy**, **0.9715 ROC-AUC**). The model used two prior grades, so this result doesn’t establish how well it would work before grades are available.

[Notebook](https://github.com/NFS001/student_performance_prediction/blob/main/CSE422_Project.ipynb) · [Source code](https://github.com/NFS001/student_performance_prediction)  
Python · scikit-learn

<a href="assets/stills/students.png">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/students-mobile.png">
    <source media="(max-width: 600px)" srcset="assets/motion/students-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/students.png">
    <img width="100%" src="assets/motion/students.gif" alt="Test accuracy for logistic regression 91.14%, neural network 84.81% and KNN 63.29%.">
  </picture>
</a>

[Confusion matrix](assets/source/matrix.jpg) · [Full chart](assets/stills/students.png)

<details>
<summary>Inspect the K-means clusters in two dimensions</summary>

![Saved PCA scatter plot of two K-means clusters.](assets/source/pca.jpg)

I used PCA to visualize the clusters. The colors represent unsupervised groups, formed without the pass/fail labels.

</details>

## Web and interactive projects

### InternPrangon

I led a **four-person team** building an internship platform. I worked on generating résumés from student profiles so applicants could reuse their details. Students can upload CVs and track applications. Admins verify companies.

[Live demo](https://internprangon.vercel.app/) · [Source code](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps) · [Launch clip](assets/motion/intern-launch.mp4)  
React · TypeScript · Express · MongoDB

<a href="assets/source/home.jpg">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/intern.png">
    <source media="(max-width: 600px)" srcset="assets/motion/intern.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/intern-wide.png">
    <img width="100%" src="assets/motion/intern-wide.gif" alt="Recorded scroll from the InternPrangon search screen to featured internships.">
  </picture>
</a>

[Full-resolution recording](assets/source/intern-browse.mp4) · [Search filters](assets/source/results.jpg)

### CollectQuest

I adapted CollectQuest for phones with a touch joystick and swipe aiming. I also added private one-on-one matches. Players race to collect shapes on procedurally generated terrain.

[Play in browser](https://collectquest.vercel.app/) · [Source code](https://github.com/NFS001/CollectQuest)  
Three.js · JavaScript · Python · PyOpenGL

<a href="assets/stills/quest.png">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/quest.png">
    <source media="(max-width: 600px)" srcset="assets/motion/quest.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/quest-wide.png">
    <img width="100%" src="assets/motion/quest-wide.gif" alt="Recorded CollectQuest gameplay with jumps and side steps on the voxel grid. Use the joystick to move and swipe to aim.">
  </picture>
</a>

## Engineering foundations

- **[UniPulse](https://github.com/NFS001/UNIPULSE)** · I used PHP and MySQL to calculate blood inventory from campus donations.
- **[MiniVSFS](https://github.com/NFS001/MiniVSFS)** · I built C tools to create a filesystem image and add files. A 512 KiB test image contained 128 blocks and 256 inodes.
- **File Organizer** · I wrote a Python utility that groups loose files into folders by extension. The repository is private.

<details>
<summary>See the UniPulse interface and a MiniVSFS terminal run</summary>

**UniPulse interface**

![UniPulse homepage template with donation and request actions, rendered locally without donor data.](assets/source/campus.jpg)

**MiniVSFS terminal run**

<a href="assets/stills/mini.png">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/mini.png">
    <img width="100%" src="assets/motion/mini.gif" alt="Verified MiniVSFS output for a 512 KiB image with 128 blocks and 256 inodes.">
  </picture>
</a>

I ran `./mkfs_builder` with `--image fs.img`, `--size-kib 512` and `--inodes 256`.

The builder created **fs.img** with the following layout.

- Total blocks — **128**
- Inodes — **256**
- Data blocks — **117**

</details>

## Current research

**Interpreting the Internal Mechanisms of Program Repair** · Undergraduate thesis in progress

I’m investigating how large language models identify and repair software bugs. Can a model locate the faulty code even when its proposed patch fails a test?

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/stills/research-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/motion/research-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/stills/research.png">
  <img width="100%" src="assets/motion/research.gif" alt="Illustrative repair of an off-by-one index check, from a faulty condition to a boundary test.">
</picture>

*Illustrative example, not a thesis result.* For a zero-based index, the guard should reject the first position beyond the array. The boundary test checks that exact case.

### What I'm exploring next

I’m learning how to evaluate AI agents when a tool fails or a fix breaks another test. When should an agent retry, change its plan or ask for help? My thesis explores how language models reason about code as they move from locating a bug to proposing a fix.

[Connect on LinkedIn](https://www.linkedin.com/in/nafis-uddin-chowdhury-49bb71348/)
