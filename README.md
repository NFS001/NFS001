<a name="dhaka-loop" id="dhaka-loop"></a>

<p align="center"><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/dhaka-m.png"><source media="(max-width: 680px)" srcset="assets/loop/dhaka-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/dhaka.png"><img width="100%" src="assets/loop/dhaka.gif" alt="Nafis Uddin Chowdhury — an illustrated train crosses Dhaka at sunset."></picture><br><a href="#user-content-market"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-market-m.png"><img width="20%" src="assets/loop/route-market.png" alt="Market — LenDen grocery orders"></picture></a><a href="#user-content-bench"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-bench-m.png"><img width="20%" src="assets/loop/route-bench.png" alt="Bench — Smart bin and thermometer"></picture></a><a href="#user-content-lab"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-lab-m.png"><img width="20%" src="assets/loop/route-lab.png" alt="Lab — Code repair and headline classification"></picture></a><a href="#user-content-arcade"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-arcade-m.png"><img width="20%" src="assets/loop/route-arcade.png" alt="Arcade — Play CollectQuest"></picture></a><a href="#user-content-campus"><picture><source media="(max-width: 680px)" srcset="assets/loop/route-campus-m.png"><img width="20%" src="assets/loop/route-campus.png" alt="Campus — Campus projects and systems"></picture></a></p>

I'm **Nafis**, a final-year Computer Science and Engineering student at BRAC University. I went from tracing faults on a breadboard to studying how language models debug code. **Can a model find a bug even when it can’t fix it?**

Pick a stop on the **Dhaka Loop** to explore my work, from a grocery shop at sunset to campus at sunrise.

<a name="market" id="market"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/market-m.png"><source media="(max-width: 680px)" srcset="assets/loop/market-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/market.png"><img width="100%" src="assets/loop/market.gif" alt="Market — LenDen grocery orders"></picture></h2>

### LenDen · When a delivery comes up short

A shopkeeper orders three packs from two suppliers. Only two arrive. What should the stock count and the invoice say?

I led the React and TypeScript frontend for **LenDen**, where grocery shops in Bangladesh can order in Bangla or English. I also helped reconcile stock and invoices for short deliveries and tested the inventory and returns workflows.

[Open LenDen](https://lenden-xi.vercel.app/) · [Source](https://github.com/NFS001/LenDen) · [Browser tests](https://github.com/NFS001/LenDen/tree/main/frontend/e2e)

[![LenDen demo cart with three packs from two suppliers and a subtotal of BDT 1,209.](assets/projects/cart.jpg)](assets/projects/cart.jpg)

[Reorder suggestion](assets/projects/stock.jpg) · [Delivery route](assets/projects/route.jpg) · [Confirmed receipt](assets/projects/receipt.jpg)

*These are separate demo screens. The short delivery is an example. Online payments and supplier settlements are simulated.*

[Route map](#user-content-dhaka-loop) · [Next stop — Bench](#user-content-bench)

<a name="bench" id="bench"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/bench-m.png"><source media="(max-width: 680px)" srcset="assets/loop/bench-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/bench.png"><img width="100%" src="assets/loop/bench.gif" alt="Bench — Smart bin and thermometer"></picture></h2>

### Sorting wet and dry waste

Our four-person team built a touchless bin. An Arduino reads a moisture sensor and tilts a tray toward the wet or dry compartment. Two ultrasonic sensors measure how full the compartments are.

<p align="center"><a href="assets/projects/bin.jpg"><img width="49%" src="assets/projects/bin.jpg" alt="The touchless sorting bin built by our team."></a><a href="assets/projects/bin-wiring.jpg"><img width="49%" src="assets/projects/bin-wiring.jpg" alt="Arduino wiring from our report."></a></p>

[Open prototype photo](assets/projects/bin.jpg) · [Trace the wiring](assets/projects/bin-wiring.jpg)

Built with Hrithik Dev, Ramisha Hossain and Nahid Hassan Lemon.

### A thermometer without a microcontroller

Moshee-Ur Rahman and I amplified the signal from an LM35 temperature sensor. A bank of comparators checks the voltage against a series of thresholds. Digital logic then turns the 4-bit reading into two decimal digits.

<p align="center"><a href="assets/projects/meter.jpg"><img width="44%" src="assets/projects/meter.jpg" alt="Our thermometer and two-digit display."></a><a href="assets/projects/meter-wiring.jpg"><img width="54%" src="assets/projects/meter-wiring.jpg" alt="The 4-bit comparator and logic circuit from our report."></a></p>

[Open breadboard photo](assets/projects/meter.jpg) · [Read the circuit diagram](assets/projects/meter-wiring.jpg)

[Route map](#user-content-dhaka-loop) · [Next stop — Lab](#user-content-lab)

<a name="lab" id="lab"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/lab-m.png"><source media="(max-width: 680px)" srcset="assets/loop/lab-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/lab.png"><img width="100%" src="assets/loop/lab.gif" alt="Lab — Code repair and headline classification"></picture></h2>

### Inside a code repair

For my undergraduate thesis, I’m studying how language models locate and repair software bugs. I want to separate two abilities that a single pass or fail score can blur together. Did the model find the faulty line? Did its change actually fix the problem?

**Try a repair.** A group can board if it has at least one passenger and everyone fits. This function turns away a group that would fill the last seats.

~~~python
def can_board(group_size, seats_left):
    return group_size < seats_left
~~~

Which replacement passes both rules? Open a patch to test your reasoning.

<details>
<summary>Patch A &nbsp; <code>return group_size &lt;= seats_left</code></summary>

A group of three can now take the last three seats. But a group of zero also gets through. Try the other patch.

</details>

<details>
<summary>Patch B &nbsp; <code>return 0 &lt; group_size &lt;= seats_left</code></summary>

With three seats left, groups of zero and four are rejected, and a group of three can board. Here’s your ticket.

<img src="assets/loop/ticket.png" width="500" alt="Dhaka Loop souvenir ticket with a cat conductor and the title Bug Fixer.">

</details>

*This puzzle illustrates my research question. My thesis is still in progress.*

### How much should you clean a headline?

Moshee-Ur Rahman and I compared eight models under three preprocessing strategies. I prepared the model comparisons and figures. Here’s what happened to the same BiLSTM on **12,000 held-out headlines**.

| Preprocessing | Accuracy | Macro-F1 |
| --- | ---: | ---: |
| None | 91.32% | 91.27% |
| Optimum | **92.13%** | **92.12%** |
| Extreme | 91.57% | 91.54% |

The most aggressive preprocessing lost 0.56 percentage points of accuracy compared with the best run.

[Team repository](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification) · [Experiment notebook](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification/blob/main/Optimum%20Preprocessing.ipynb) · [All 24 results](assets/projects/headlines.csv)

[Route map](#user-content-dhaka-loop) · [Next stop — Arcade](#user-content-arcade)

<a name="arcade" id="arcade"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/arcade-m.png"><source media="(max-width: 680px)" srcset="assets/loop/arcade-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/arcade.png"><img width="100%" src="assets/loop/arcade.gif" alt="Arcade — Play CollectQuest"></picture></h2>

### CollectQuest · Racing for shapes

I adapted the game for phones with a touch joystick for movement and swipe controls for aiming. I also added private one-on-one matches. Players race to collect shapes on procedurally generated terrain.

<p align="center"><a href="https://collectquest.vercel.app/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/quest.png"><img width="560" src="assets/projects/quest.gif" alt="CollectQuest gameplay on a voxel landscape."></picture></a></p>

[Play CollectQuest](https://collectquest.vercel.app/) · [View the code](https://github.com/NFS001/CollectQuest) · [Watch the recording](assets/projects/quest-play.mp4)

[Route map](#user-content-dhaka-loop) · [Next stop — Campus](#user-content-campus)

<a name="campus" id="campus"></a>

<h2><picture><source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="assets/loop/campus-m.png"><source media="(max-width: 680px)" srcset="assets/loop/campus-m.gif"><source media="(prefers-reduced-motion: reduce)" srcset="assets/loop/campus.png"><img width="100%" src="assets/loop/campus.gif" alt="Campus — Campus projects and systems"></picture></h2>

### InternPrangon · One profile for many applications

I led a four-person team building **InternPrangon** with React, Express and MongoDB. I worked on generating résumés from student profiles so applicants could reuse the information they had already entered.

<p align="center"><a href="https://internprangon.vercel.app/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/intern.png"><img width="576" src="assets/projects/intern.gif" alt="Recorded tour of the InternPrangon search page."></picture></a></p>

[Browse internships](https://internprangon.vercel.app/) · [Client and server](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps) · [Launch clip](assets/projects/intern-launch.mp4) · [Full recording](assets/projects/intern-browse.mp4)

### UniPulse · Campus blood inventory

I used PHP and MySQL to calculate available blood supplies from campus donation records.

[![Locally rendered UniPulse homepage template with donation and blood request actions.](assets/projects/campus.jpg)](https://github.com/NFS001/UNIPULSE)

[Source](https://github.com/NFS001/UNIPULSE) · [Database schema](https://github.com/NFS001/UNIPULSE/blob/main/setup_db.sql) · *Local template preview without donor data.*

### Can earlier grades predict a pass?

I used scikit-learn to compare three classifiers and applied SMOTE only to the training data. Logistic regression classified **72 of 79 students correctly** on one test split, with 91.14% accuracy and 0.9715 ROC-AUC. The model used two previous grades. The result tells us little about predicting outcomes before those grades exist.

[Notebook](https://github.com/NFS001/student_performance_prediction/blob/main/CSE422_Project.ipynb) · [Confusion matrix](assets/projects/matrix.jpg) · [K-means clusters](assets/projects/pca.jpg) · [Source](https://github.com/NFS001/student_performance_prediction)

### Two ways to organize files

I wrote a Python utility that sorts files by extension. That repository is private. In [MiniVSFS](https://github.com/NFS001/MiniVSFS), I worked one layer lower, writing C tools to create a filesystem image and add files.

~~~sh
./mkfs_builder --image fs.img --size-kib 512 --inodes 256
~~~

My [builder](https://github.com/NFS001/MiniVSFS/blob/main/mkfs_builder.c) produced a 512 KiB image with **128 blocks, 256 inodes and 117 data blocks**.

---

I’m working toward AI engineering. I want to learn how to evaluate an agent when a tool fails, and how to tell when it should retry, change course or ask for help.

<a href="https://www.linkedin.com/in/nafis-uddin-chowdhury-49bb71348/"><picture><source media="(max-width: 680px)" srcset="assets/loop/linkedin-m.png"><img width="100%" src="assets/loop/linkedin.png" alt="Connect with Nafis on LinkedIn"></picture></a>

[Return to the route map](#user-content-dhaka-loop)
