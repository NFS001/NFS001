<a name="dhaka-loop" id="dhaka-loop"></a>

<p align="center"><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/dhaka-m.png"><source media="(max-width: 680px)" srcset="assets/loop/dhaka-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/dhaka.png"><img width="100%" src="assets/loop/dhaka.gif" alt="Nafis Uddin Chowdhury — a train crosses the Dhaka Loop at sunset."></picture><br><a href="#user-content-market"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-market-m.png"><img width="20%" src="assets/loop/route-market.png" alt="Market — LenDen grocery orders"></picture></a><a href="#user-content-bench"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-bench-m.png"><img width="20%" src="assets/loop/route-bench.png" alt="Bench — Smart bin and thermometer"></picture></a><a href="#user-content-lab"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-lab-m.png"><img width="20%" src="assets/loop/route-lab.png" alt="Lab — Code repair and headline classification"></picture></a><a href="#user-content-arcade"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-arcade-m.png"><img width="20%" src="assets/loop/route-arcade.png" alt="Arcade — Play CollectQuest"></picture></a><a href="#user-content-campus"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-campus-m.png"><img width="20%" src="assets/loop/route-campus.png" alt="Campus — Campus projects and systems"></picture></a></p>

<p align="center"><a href="#user-content-market"><b>LenDen</b></a> &nbsp;|&nbsp; <a href="#user-content-ai-nlp"><b>AI &amp; NLP</b></a> &nbsp;|&nbsp; <a href="#user-content-lab"><b>Research</b></a></p>

I'm **Nafis**, a final-year Computer Science and Engineering student at BRAC University. I went from tracing faults on a breadboard to studying how language models debug code. [**Can a model find a bug even when it can’t fix it?**](#user-content-lab)

<h3><sub><img width="26" height="26" align="middle" alt="" src="assets/loop/kit-toolbox.png"></sub>&nbsp; Engineering toolkit</h3>

<p><a href="https://github.com/NFS001/student_performance_prediction/blob/main/CSE422_Project.ipynb"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-python.png"></sub>&nbsp;Python</kbd></a> <a href="https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification/blob/main/Optimum%20Preprocessing.ipynb"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-nlp.png"></sub>&nbsp;NLP</kbd></a> <a href="#user-content-student"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-sklearn.png"></sub>&nbsp;scikit-learn</kbd></a> <a href="https://github.com/NFS001/LenDen/tree/main/frontend"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-react.png"></sub>&nbsp;React</kbd></a> <a href="https://github.com/NFS001/LenDen/blob/main/frontend/tsconfig.app.json"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-typescript.png"></sub>&nbsp;TypeScript</kbd></a> <a href="https://github.com/NFS001/LenDen/blob/main/backend/app/main.py"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-fastapi.png"></sub>&nbsp;FastAPI</kbd></a> <a href="https://github.com/NFS001/LenDen/tree/main/backend/migrations"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-postgres.png"></sub>&nbsp;PostgreSQL</kbd></a> <a href="https://github.com/NFS001/LenDen/tree/main/frontend/e2e"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-testing.png"></sub>&nbsp;Testing</kbd></a> <a href="#user-content-bench"><kbd><sub><img width="22" height="22" align="middle" alt="" src="assets/loop/kit-arduino.png"></sub>&nbsp;Arduino</kbd></a></p>

<a name="market" id="market"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/market-m.png"><source media="(max-width: 680px)" srcset="assets/loop/market-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/market.png"><img width="100%" src="assets/loop/market.gif" alt="Market — LenDen grocery orders"></picture></h2>

### LenDen · Short deliveries

A shop orders three packs from two suppliers but receives and accepts only two. **Stock rises by two.** Once the shop confirms receipt, each supplier can invoice only for accepted quantities.

I led the React and TypeScript frontend for **LenDen**, a Bangla and English ordering app for grocery shops in Bangladesh. I helped reconcile short deliveries and tested stock updates and returns.

[Open LenDen](https://lenden-xi.vercel.app/) · [Source](https://github.com/NFS001/LenDen) · [Reconciliation test](https://github.com/NFS001/LenDen/blob/main/backend/tests/test_invoicing_reconciliation.py#L97-L142) · [Browser tests](https://github.com/NFS001/LenDen/tree/main/frontend/e2e)

[![LenDen demo cart with three packs from two suppliers and a subtotal of BDT 1,209.](assets/projects/cart.jpg)](assets/projects/cart.jpg)

[Reorder suggestion](assets/projects/stock.jpg) · [Delivery route](assets/projects/route.jpg) · [Confirmed receipt](assets/projects/receipt.jpg)

*Separate demo screens. The shortage is illustrative. Online payments and supplier settlements are simulated.*

[Dhaka Loop map](#user-content-dhaka-loop) · [Next stop — Bench](#user-content-bench)

<a name="bench" id="bench"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/bench-m.png"><source media="(max-width: 680px)" srcset="assets/loop/bench-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/bench.png"><img width="100%" src="assets/loop/bench.gif" alt="Bench — Smart bin and thermometer"></picture></h2>

### Sorting wet and dry waste

Our team built a touchless bin. An Arduino reads a moisture sensor and tilts a tray to sort wet and dry waste. Two ultrasonic sensors track how full each side is.

<p align="center"><a href="assets/projects/bin.jpg"><img width="49%" src="assets/projects/bin.jpg" alt="The touchless sorting bin built by our team."></a><a href="assets/projects/bin-wiring.jpg"><img width="49%" src="assets/projects/bin-wiring.jpg" alt="Arduino wiring from our report."></a></p>

[Open prototype photo](assets/projects/bin.jpg) · [Trace the wiring](assets/projects/bin-wiring.jpg)

Built with Hrithik Dev, Ramisha Hossain and Nahid Hassan Lemon.

### A thermometer without a microcontroller

Moshee-Ur Rahman and I amplified an LM35 sensor’s output. Comparators turn the voltage into a 4-bit reading, which digital logic converts to two decimal digits.

<p align="center"><a href="assets/projects/meter.jpg"><img width="44%" src="assets/projects/meter.jpg" alt="Our thermometer and two-digit display."></a><a href="assets/projects/meter-wiring.jpg"><img width="54%" src="assets/projects/meter-wiring.jpg" alt="The 4-bit comparator and logic circuit from our report."></a></p>

[Open breadboard photo](assets/projects/meter.jpg) · [Read the circuit diagram](assets/projects/meter-wiring.jpg)

[Dhaka Loop map](#user-content-dhaka-loop) · [Next stop — Lab](#user-content-lab)

<a name="lab" id="lab"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/lab-m.png"><source media="(max-width: 680px)" srcset="assets/loop/lab-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/lab.png"><img width="100%" src="assets/loop/lab.gif" alt="Lab — Code repair and headline classification"></picture></h2>

### Interpreting the Internal Mechanisms of Program Repair in Large Language Models

*Undergraduate thesis in progress · BRAC University*

Our team of four studies how language models detect, locate and repair bugs. I’m exploring where a model represents a mismatch between code and its requirements, and whether that signal survives a rewrite that preserves behavior.

### Try a repair

*Illustrative puzzle, separate from our thesis experiments.*

A group of `n` passengers can board if it’s nonempty and everyone fits. This code rejects an exact fit.

~~~python
def can_board(n, seats):
    return n < seats
~~~

Which patch handles both cases?

<details>
<summary>Patch A · <code>n &lt;= seats</code></summary>

A group of three can now take the last three seats. But a group of zero also gets through. Try the other patch.

</details>

<details>
<summary>Patch B · <code>0 &lt; n &lt;= seats</code></summary>

With three seats left, groups of zero and four are rejected, and a group of three can board. Here’s your ticket.

<img src="assets/loop/ticket.png" width="500" alt="Dhaka Loop souvenir ticket with a cat conductor and the title Bug Fixer.">

</details>

<a name="ai-nlp" id="ai-nlp"></a>

### AI & NLP · How much should you clean a headline?

Moshee-Ur Rahman and I tested eight models with three preprocessing strategies. I prepared the comparisons and figures. Here’s BiLSTM accuracy and macro-F1 on **12,000 held-out headlines**.

| Prep | Acc. | F1 |
| --- | ---: | ---: |
| None | 91.32% | 91.27% |
| Optimum | **92.13%** | **92.12%** |
| Extreme | 91.57% | 91.54% |

Extreme cleaning cost 0.56 percentage points of accuracy versus the best run.

[Team repository](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification) · [Experiment notebook](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification/blob/main/Optimum%20Preprocessing.ipynb) · [All 24 results](assets/projects/headlines.csv)

[Dhaka Loop map](#user-content-dhaka-loop) · [Next stop — Arcade](#user-content-arcade)

<a name="arcade" id="arcade"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/arcade-m.png"><source media="(max-width: 680px)" srcset="assets/loop/arcade-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/arcade.png"><img width="100%" src="assets/loop/arcade.gif" alt="Arcade — Play CollectQuest"></picture></h2>

### CollectQuest · Racing for shapes

Players race to collect shapes on procedurally generated terrain. I added a touch joystick and swipe aiming for phones, plus private one-on-one matches.

<p align="center"><a href="https://collectquest.vercel.app/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/quest.png"><img width="560" src="assets/projects/quest.gif" alt="CollectQuest gameplay on a voxel landscape."></picture></a></p>

[Play CollectQuest](https://collectquest.vercel.app/) · [View the code](https://github.com/NFS001/CollectQuest) · [Watch the recording](assets/projects/quest-play.mp4)

[Dhaka Loop map](#user-content-dhaka-loop) · [Next stop — Campus](#user-content-campus)

<a name="campus" id="campus"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/campus-m.png"><source media="(max-width: 680px)" srcset="assets/loop/campus-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/campus.png"><img width="100%" src="assets/loop/campus.gif" alt="Campus — Campus projects and systems"></picture></h2>

[Student prediction](#user-content-student) · [Campus apps](#user-content-apps) · [File systems](#user-content-files)

<a name="student" id="student"></a>

### Student performance prediction

I compared three scikit-learn classifiers with SMOTE on training data only. Logistic regression predicted **72 of 79** pass/fail outcomes correctly on one split (91.14% accuracy, 0.9715 ROC-AUC). The model used two earlier grades. Its accuracy before those grades are available is unknown.

[Notebook](https://github.com/NFS001/student_performance_prediction/blob/main/CSE422_Project.ipynb) · [Confusion matrix](assets/projects/matrix.jpg) · [K-means clusters](assets/projects/pca.jpg) · [Source](https://github.com/NFS001/student_performance_prediction)

<a name="apps" id="apps"></a>

### Campus apps

I led the four-person **InternPrangon** team and helped turn student profiles into reusable résumés with React, Express and MongoDB.

<p align="center"><a href="https://internprangon.vercel.app/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/intern.png"><img width="576" src="assets/projects/intern.gif" alt="Recorded tour of the InternPrangon search page."></picture></a></p>

[Browse internships](https://internprangon.vercel.app/) · [Client and server](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps) · [Launch clip](assets/projects/intern-launch.mp4) · [Full recording](assets/projects/intern-browse.mp4)

For **UniPulse**, I used PHP and MySQL to calculate campus blood supplies from donation records.

[![Locally rendered UniPulse homepage template with donation and blood request actions.](assets/projects/campus.jpg)](https://github.com/NFS001/UNIPULSE)

[Source](https://github.com/NFS001/UNIPULSE) · [Database schema](https://github.com/NFS001/UNIPULSE/blob/main/setup_db.sql) · *Local template preview without donor data.*

<a name="files" id="files"></a>

### File systems and utilities

I wrote a private Python utility to sort files by extension. For [MiniVSFS](https://github.com/NFS001/MiniVSFS), I wrote C tools to create a filesystem image and add files.

~~~sh
./mkfs_builder \
  --image fs.img \
  --size-kib 512 \
  --inodes 256
~~~

My [builder](https://github.com/NFS001/MiniVSFS/blob/main/mkfs_builder.c) produced a 512 KiB image with **128 blocks, 256 inodes and 117 data blocks**.

---

I’m working toward AI engineering. I want to learn how to evaluate agents when a tool fails. When should an agent retry, change course or ask for help?

<a href="https://www.linkedin.com/in/nafis-uddin-chowdhury-49bb71348/"><picture><source media="(max-width: 680px)" srcset="assets/loop/linkedin-m.png"><img width="100%" src="assets/loop/linkedin.png" alt="Connect with Nafis on LinkedIn"></picture></a>

[Return to the route map](#user-content-dhaka-loop)

