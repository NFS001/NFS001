# Project evidence

The pixel scenes and puzzle are original illustrations. The city is a fictional route through Dhaka. The patch exercise is a toy example for the reader, independent of any thesis findings.

The files in assets/projects are unmodified project media and measurements from the [published profile materials](https://github.com/NFS001/NFS001/tree/432f3c07be0c2c3d06153737ff029dcfc76a18ed/assets). The original teams retain credit for their respective projects.

- The nine-second LenDen tour uses five separate project demo screens from the team’s frontend story assets (stock, invoice, route, chat and sales). The animated navigation and transitions are illustrative. Payments and settlements are simulated. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
- LenDen screenshots are from the team's demonstration. The cart, reorder, route and receipt are separate examples. The route uses OpenStreetMap data, [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
- The smart bin and thermometer photos and diagrams are from the two team reports. The README names the contributors.
- The headline results table uses the Bi-LSTM rows of the included 24-row CSV. The headline study was a collaboration with Moshee-Ur Rahman. The student prediction figures come from the saved notebook outputs.
- CollectQuest and InternPrangon loops are the project recordings without the earlier profile captions. MP4 files and reduced-motion stills are also included.
- The UniPulse template preview was rendered locally without donor records. MiniVSFS output reflects a verified image build.

The files in assets/loop contain the custom chapter illustrations, route map, souvenir and motion alternatives.

---

## Previous profile artwork and build notes

The files in the original motion, stills, icons and source folders are retained for reference. The scripts below rebuild that earlier design.


The README uses relative files. Everything needed to display the profile is in `assets/`. Files in `source/` are selected visual inputs and a results table. Files in `stills/` include poster frames and mobile diagrams. GIFs are silent.

| Files | Source and verification |
| --- | --- |
| hero, journey, research | Original drawings and symbols. The moving signal illustrates the learning path. The program repair diagram is conceptual. No thesis inputs or results are included. |
| lenden | Four cropped demo screens from the team’s project documentation, arranged as an explanatory sequence. They show separate examples, not a continuous customer transaction. Checked against the [project](https://github.com/NFS001/LenDen), technical report contribution table and commits. Map © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). |
| headlines | Replotted from the [team comparison table](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification) by Moshee-Ur Rahman and Nafis Uddin Chowdhury. “None”, “Optimum” and “Extreme” are preprocessing labels. The [saved output](https://github.com/mosheeurrahman/Comparative-Analysis-on-Text-Classification/blob/main/Optimum%20Preprocessing.ipynb) gives 0.92125 accuracy, 0.921158 macro-F1 and 12,000 test examples. The text of the report varies by 0.01 percentage point. The chart follows the table and rounds accuracy half up. |
| students, matrix, pca | [Saved notebook](https://github.com/NFS001/student_performance_prediction/blob/main/CSE422_Project.ipynb), zero-based cells 27, 30, 42, 49 and 59. G1 and G2 retained. The split used random state 42. Confusion counts 25, 2, 5, 47 give 72/79, with ROC-AUC 0.971510. No retraining or deployment claimed. |
| intern | Original browser captures from [InternPrangon](https://internprangon.vercel.app/) showing a public search and filters. The panel is cropped to exclude results. Credit to the [four-member team](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps). |
| quest | Silent frames of a local browser session playing [CollectQuest](https://collectquest.vercel.app/). The sprite sheet stores the sampled frames in reading order. [Project and contributors](https://github.com/NFS001/CollectQuest). |
| bin, bin-wiring | Team report *Touchless Smart Bin with Wet/Dry Segregation*, figures 1 and 2. Nafis Uddin Chowdhury, Hrithik Dev, Ramisha Hossain and Nahid Hassan Lemon. Arduino control sequence checked against the sketch. |
| meter, meter-wiring | Team report *Design and Implementation of a 4-Bit Flash ADC Based Digital Thermometer Using Discrete Analog and Digital Logic*, figures 5 and 6. Moshee-Ur Rahman and Nafis Uddin Chowdhury. The photos and diagrams are static figures from the report. |
| campus | Local rendering of the [UniPulse](https://github.com/NFS001/UNIPULSE) home template and original stylesheet without session navigation or a database feed. |
| mini | Typeset transcript of an actual [MiniVSFS](https://github.com/NFS001/MiniVSFS) run. Checked 524,288 bytes, 128 blocks, 256 inodes, 117 data blocks. |

Project imagery belongs to its respective creators. The 10 local tech logos are from [Devicon](https://github.com/devicons/devicon/tree/32fe1d3b3f36ad11f90ab94f7db59738139c2bf6), MIT license in assets/icons/DEVICON-LICENSE.txt. Trademarks belong to the respective owners. Team credits identify the sources without granting redistribution rights. Verify team permission for publishing report figures. Font files are Plus Jakarta Sans and Newsreader from Fontsource under the SIL Open Font License. Both license notices accompany the fonts.

The hero, journey and research animations have separate desktop and mobile versions. All GIFs use a 40 ms frame delay and a fixed palette per file. The original stills remain available through reduced-motion sources. Full-size figures and raw results stay linked separately.

### Motion sources

- LenDen uses a timed wipe between four genuine demo screens with a separate mobile layout. This illustrates the workflow across examples rather than a single recorded transaction.
- InternPrangon uses a 1152 × 648 browser capture of the public homepage scrolling to featured internships and back. Each of the 110 recorded views is scaled down to 576 × 324 at 25 fps. The desktop frame adds a stationary 264 px caption. The original launch excerpt is separately linked. Listings shown reflect the moment of capture.
- CollectQuest uses a new recording of the public game. The browser advanced in 40 ms increments for each rendered frame. A ten-frame overlap at the cut eases the return. The desktop caption stays fixed. The original screenshot sheet supplies the still.
- Both model charts animate teal guides over fixed measurements. Burnt orange marks the highest accuracy. Small screens use the narrower charts. The two hardware diagrams highlight the steps in sequence, with real photographs held still. Mobile versions stack the photo, schematic and annotated steps. MiniVSFS highlights the lines of the verified transcript in the expandable section.
- The two browser recordings are silent. The project GIFs are regenerated from the included media. FFmpeg applies scaling and a fixed palette without motion interpolation.

The on-demand clip comes from the team’s [launch video](https://github.com/NFS001/InternPrangon---Smart-Choices-for-Your-First-Steps/blob/main/frontend/public/internprangon-launch-37s.mp4). It illustrates search with sample data. The edit preserves source timing and removes sound. To reproduce from the original launch.mp4, use the following command.

```sh
ffmpeg -ss 7.8 -i launch.mp4 -t 7.8 -an -map_metadata -1 -vf "crop=1440:810:240:134,scale=960:540:flags=lanczos" -c:v libx264 -pix_fmt yuv420p -crf 18 -fps_mode passthrough -movflags +faststart assets/motion/intern-launch.mp4
```

## Rebuild

With Python 3.10 or newer and Pillow 11 or newer installed, run `python scripts/build.py` from this directory. It rebuilds the diagrams, posters and introductory and research loops. Then run `python scripts/projects.py` with FFmpeg on PATH or the imageio-ffmpeg package installed to render the project loops offline. Letterforms and GIF byte sizes may vary across Pillow versions.

For the optional terminal check, obtain [mkfs_builder.c at the tested revision](https://github.com/NFS001/MiniVSFS/blob/3568449c4697758e9067012bd2c26ab61ee76938/mkfs_builder.c), place it next to `scripts/verify_mini.py` and run `python scripts/verify_mini.py` with GCC on the path. The check uses a temporary directory.

The narrow headline chart selects the three BiLSTM rows from the comparison CSV. The narrow student chart shows the same test split as the full chart. The desktop CollectQuest caption sits beside the original 560 × 316 frame. Each toolkit category uses two Devicon logos to open its supporting links.
