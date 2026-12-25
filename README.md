# NABNP: Learning-Free Point Cloud Denoising

[![DOI](https://img.shields.io/badge/DOI-10.3390%2Fapp16136635-1f6feb)](https://doi.org/10.3390/app16136635)
[![Journal](https://img.shields.io/badge/Applied%20Sciences-2026%2C%2016(13)%2C%206635-12324a)](https://www.mdpi.com/2076-3417/16/13/6635)
[![Open access PDF](https://img.shields.io/badge/PDF-open%20access-c62828)](paper/Janowski_et_al_2026_Applied_Sciences_16_6635.pdf)
[![Article license: CC BY 4.0](https://img.shields.io/badge/Article-CC%20BY%204.0-2e7d32)](https://creativecommons.org/licenses/by/4.0/)
[![Code license: MIT](https://img.shields.io/badge/Code-MIT-2e7d32)](LICENSE)
[![Cite this work](https://img.shields.io/badge/Cite-BibTeX%20%7C%20RIS%20%7C%20EndNote-6a1b9a)](#how-to-cite)

Official Python implementation of **Noise-Adaptive Bilateral Normal Projection (NABNP)**, from the peer-reviewed article:

> **Janowski, A.; Karkınlı, A.E.; Hüsrevoğlu, M.; Taşkanat, T.; Kesikoğlu, A.** A Learning-Free Noise-Adaptive Framework for Feature-Preserving Point Cloud Denoising. *Applied Sciences* **2026**, *16*(13), 6635. **https://doi.org/10.3390/app16136635**

[Read online](https://www.mdpi.com/2076-3417/16/13/6635) · [Download PDF](paper/Janowski_et_al_2026_Applied_Sciences_16_6635.pdf) · [Copy a citation](#how-to-cite) · [Results](#key-results) · [Run the code](#quick-start) · [Türkçe özet](#türkçe-özet)

![Noisy Bunny point cloud, the NABNP result and the clean reference](figures/social_preview.png)

## Publication details

| | |
|---|---|
| **Title** | A Learning-Free Noise-Adaptive Framework for Feature-Preserving Point Cloud Denoising |
| **Authors** | Artur Janowski (corresponding author) [![ORCID](https://img.shields.io/badge/ORCID-0000--0002--5535--408X-a6ce39)](https://orcid.org/0000-0002-5535-408X)<br>Ahmet Emin Karkınlı [![ORCID](https://img.shields.io/badge/ORCID-0000--0001--7216--6251-a6ce39)](https://orcid.org/0000-0001-7216-6251)<br>Mustafa Hüsrevoğlu [![ORCID](https://img.shields.io/badge/ORCID-0000--0003--1324--9617-a6ce39)](https://orcid.org/0000-0003-1324-9617)<br>Talha Taşkanat [![ORCID](https://img.shields.io/badge/ORCID-0000--0001--6273--9298-a6ce39)](https://orcid.org/0000-0001-6273-9298)<br>Abdüsselam Kesikoğlu [![ORCID](https://img.shields.io/badge/ORCID-0000--0003--4976--0791-a6ce39)](https://orcid.org/0000-0003-4976-0791) |
| **Affiliations** | University of Warmia and Mazury in Olsztyn, Poland; Niğde Ömer Halisdemir University, Erciyes University and Kayseri University, Türkiye |
| **Journal** | *Applied Sciences* (MDPI), ISSN 2076-3417 |
| **Volume, issue, article** | 16 (13), 6635 |
| **Published** | 2 July 2026 |
| **DOI** | [10.3390/app16136635](https://doi.org/10.3390/app16136635) |
| **Keywords** | point cloud denoising; feature-preserving filtering; bilateral normal refinement; normal projection; local noise estimation; learning-free geometry processing |

## What NABNP does

NABNP removes noise from 3D point clouds while keeping sharp edges and thin structures. It needs no training data and no GPU. For each point it estimates how noisy the local neighborhood is, then adapts three things to that estimate:

1. the angular bandwidth used to refine surface normals,
2. the balance between local averaging and projection along the normal,
3. the size of the position update.

Reliable neighborhoods are smoothed gently. More corrupted ones receive a stronger geometric correction.

## How to cite

If you use this code or the results, please cite the article. GitHub's **"Cite this repository"** button (right-hand panel) gives the same reference.

**BibTeX**

```bibtex
@article{Janowski2026NABNP,
  author    = {Janowski, Artur and Kark{\i}nl{\i}, Ahmet Emin and H{\"u}srevo{\u{g}}lu, Mustafa and Ta{\c{s}}kanat, Talha and Kesiko{\u{g}}lu, Abd{\"u}sselam},
  title     = {A Learning-Free Noise-Adaptive Framework for Feature-Preserving Point Cloud Denoising},
  journal   = {Applied Sciences},
  year      = {2026},
  volume    = {16},
  number    = {13},
  pages     = {6635},
  publisher = {MDPI},
  issn      = {2076-3417},
  doi       = {10.3390/app16136635},
  url       = {https://doi.org/10.3390/app16136635}
}
```

**Import into a reference manager:** [BibTeX (.bib)](citation/janowski2026.bib) · [RIS (.ris) for Zotero, Mendeley, EndNote](citation/janowski2026.ris) · [EndNote (.enw)](citation/janowski2026.enw) · [CSL-JSON](citation/janowski2026.csl.json)

**APA (7th)**

```text
Janowski, A., Karkınlı, A. E., Hüsrevoğlu, M., Taşkanat, T., & Kesikoğlu, A. (2026). A learning-free noise-adaptive framework for feature-preserving point cloud denoising. Applied Sciences, 16(13), 6635. https://doi.org/10.3390/app16136635
```

**IEEE**

```text
A. Janowski, A. E. Karkınlı, M. Hüsrevoğlu, T. Taşkanat, and A. Kesikoğlu, "A Learning-Free Noise-Adaptive Framework for Feature-Preserving Point Cloud Denoising," Applied Sciences, vol. 16, no. 13, p. 6635, Jul. 2026, doi: 10.3390/app16136635.
```

<details>
<summary><b>More styles: MDPI/ACS, MLA, Chicago, Harvard, Vancouver</b></summary>

**MDPI / ACS**

```text
Janowski, A.; Karkınlı, A.E.; Hüsrevoğlu, M.; Taşkanat, T.; Kesikoğlu, A. A Learning-Free Noise-Adaptive Framework for Feature-Preserving Point Cloud Denoising. Appl. Sci. 2026, 16, 6635. https://doi.org/10.3390/app16136635
```

**MLA (9th)**

```text
Janowski, Artur, et al. "A Learning-Free Noise-Adaptive Framework for Feature-Preserving Point Cloud Denoising." Applied Sciences, vol. 16, no. 13, July 2026, p. 6635, https://doi.org/10.3390/app16136635.
```

**Chicago (author-date)**

```text
Janowski, Artur, Ahmet Emin Karkınlı, Mustafa Hüsrevoğlu, Talha Taşkanat, and Abdüsselam Kesikoğlu. 2026. "A Learning-Free Noise-Adaptive Framework for Feature-Preserving Point Cloud Denoising." Applied Sciences 16 (13): 6635. https://doi.org/10.3390/app16136635.
```

**Harvard**

```text
Janowski, A., Karkınlı, A.E., Hüsrevoğlu, M., Taşkanat, T. and Kesikoğlu, A. (2026) 'A learning-free noise-adaptive framework for feature-preserving point cloud denoising', Applied Sciences, 16(13), 6635. Available at: https://doi.org/10.3390/app16136635.
```

**Vancouver**

```text
Janowski A, Karkınlı AE, Hüsrevoğlu M, Taşkanat T, Kesikoğlu A. A learning-free noise-adaptive framework for feature-preserving point cloud denoising. Appl Sci. 2026;16(13):6635. doi:10.3390/app16136635
```

</details>

## Key results

All values come from the article: 5 models, 13 scenarios and 10 random seeds, so 650 trials per method. Lower errors are better. The baselines are the Local Mean Filter (LMF), Local Median Filter (LMedF), Normal Bilateral Filter (NBF) and Weighted Locally Optimal Projection (WLOP).

**Wins over the 65 scenario and model combinations**

| Metric | LMF | LMedF | NBF | WLOP | **NABNP** |
|---|:-:|:-:|:-:|:-:|:-:|
| Mean squared error (MSE) | 11 | 11 | 0 | 0 | **43** |
| Chamfer distance (CD) | 12 | 9 | 0 | 0 | **44** |
| 95th percentile Hausdorff distance (HD95) | 2 | 6 | 0 | 0 | **57** |

**Mean error by scenario**

| Scenario | Metric | Noisy | LMF | LMedF | NBF | WLOP | **NABNP** |
|---|---|--:|--:|--:|--:|--:|--:|
| Noise 0.005 | CD | 0.000168 | 0.000069 | 0.000071 | 0.000100 | 0.000102 | **0.000048** |
| Noise 0.010 | CD | 0.000518 | 0.000278 | 0.000271 | 0.000394 | 0.000392 | **0.000225** |
| Noise 0.015 | CD | 0.001053 | 0.000670 | 0.000650 | 0.000868 | 0.000888 | **0.000628** |
| Noise 0.020 | CD | 0.001765 | 0.001240 | **0.001206** | 0.001519 | 0.001575 | 0.001219 |
| Noise 0.025 | CD | 0.002645 | 0.001978 | **0.001930** | 0.002337 | 0.002441 | 0.001982 |
| Outliers 1% | HD95 | 0.022307 | 0.011093 | 0.010821 | 0.014198 | 0.015072 | **0.008840** |
| Outliers 2% | HD95 | 0.023367 | 0.011552 | 0.011199 | 0.014766 | 0.015701 | **0.009270** |
| Outliers 5% | HD95 | 0.029687 | 0.014239 | 0.013374 | 0.018085 | 0.019575 | **0.012298** |
| Outliers 10% | HD95 | 0.178325 | **0.167187** | 0.168340 | 0.176811 | 0.178818 | 0.169964 |
| 75% of points kept | CD | 0.000531 | 0.000267 | 0.000261 | 0.000389 | 0.000385 | **0.000202** |
| 50% of points kept | CD | 0.000554 | 0.000254 | 0.000252 | 0.000382 | 0.000377 | **0.000177** |
| 25% of points kept | CD | 0.000612 | 0.000251 | 0.000260 | 0.000368 | 0.000370 | **0.000188** |
| Rotation | CD | 0.000518 | 0.000278 | 0.000271 | 0.000394 | 0.000392 | **0.000225** |

**Compared with trained neural denoisers (eight full-resolution cases)**

| Method | Completed | CD | HD95 | Time (s) |
|---|:-:|--:|--:|--:|
| **NABNP** (no training) | 8/8 | 0.001348 | 0.0289 | **4.64** |
| Pointfilter | 8/8 | **0.001205** | **0.0150** | 504.53 |
| ScoreDenoise | 7/8 | 0.004579 | 0.0981 | 193.51 |

**Where NABNP fits best:** low to medium noise, outliers up to 5%, sparse data and rotated data, especially when no training data or GPU is available. **Limits:** its advantage fades under the strongest noise and at 10% outliers. It is slower than simple local filters, and Pointfilter was more accurate on average in the small neural comparison.

<details>
<summary><b>Figures from the article</b></summary>

![Line chart of Chamfer distance against Gaussian noise level for six methods](figures/fig1_noise_cd.png)
*Figure 1. Chamfer Distance (CD) under additive Gaussian noise.*

![Chart of HD95 against outlier ratio](figures/fig2_outlier_hd95.png)
*Figure 2. HD95 under increasing outlier contamination.*

![Chart of Chamfer distance against share of kept points](figures/fig3_sparsity_cd.png)
*Figure 3. Chamfer Distance (CD) under point cloud sparsity.*

![Bar chart of runtime for five methods](figures/fig4_runtime.png)
*Figure 4. End-to-end runtime aggregated over all evaluated scenarios.*

![Error maps on Fandisk, Dragon, Bunny and Boxunion for each method](figures/fig5_qualitative_comparison.png)
*Figure 5. Qualitative comparison using a shared GT-reference visualization for four representative stress cases.*

Figures: Janowski et al. (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

</details>

## Quick start

Requires Python 3.9 or newer.

```bash
git clone https://github.com/Aekarkinli/Noise-Adaptive-Bilateral-Normal-Projection-NABNP-Point-Cloud-Denoising.git nabnp
cd nabnp
python -m pip install -e .
```

**Denoise your own points**

```python
import numpy as np
from nabnp import nabnp_denoise

points = np.loadtxt("my_cloud.xyz")[:, :3]   # array of shape (N, 3)
clean = nabnp_denoise(points)
```

**Denoise a PLY file**

```bash
python scripts/run_nabnp.py --input my_cloud.ply --output my_cloud_nabnp.ply
```

ASCII PLY files work out of the box. Other formats need `open3d`.

**Try it on a benchmark model.** This adds noise to the clean Fandisk model, denoises it and prints the errors against the clean model:

```bash
python scripts/run_nabnp.py --input data/pcpnet_clean/fandisk/fandisk_clean.ply --scenario Noise --parameter 0.01 --seed 1 --save-noisy outputs/fandisk_noise001_seed01.ply --output outputs/fandisk_noise001_seed01_nabnp.ply
```

Expected output: `MSE=0.00012866889, CD=0.00017653484, HD95=0.020509477`. The last digits may differ between systems.

**Reproduce the benchmark**

```bash
python scripts/run_benchmark.py --methods nabnp,noisy   # NABNP and the noisy input
python scripts/run_benchmark.py --methods all           # all learning-free methods
```

The full run takes a long time because it executes 650 trials per method. For a shorter check, limit it with `--models fandisk --seeds 1`. Results are written under `outputs/`.

## Default parameters

| Parameter | Value | Parameter | Value |
|---|--:|---|--:|
| `k` | 35 | `q` | 0.7355901032 |
| `iterations` (`T`) | 2 | `gamma` | 0.95 |
| `lambda_s` | 1.0 | `gamma_n` | 0.35 |
| `sigma_n` | 0.5 | `tau_s` | 1.0 |
| `r0` | 0.0334758913 | `beta` | 0.9 |
| `r1` | 0.1628921788 | | |

To change them, pass a `NABNPParameters` object, for example `nabnp_denoise(points, NABNPParameters(k=25))`.

## Repository contents

| Path | Content |
|---|---|
| [`src/nabnp/`](src/nabnp) | NABNP, the four baselines, metrics, scenario generator and PLY input/output |
| [`scripts/`](scripts) | Command-line scripts for one file and for the full benchmark |
| [`data/pcpnet_clean/`](data/pcpnet_clean) | Five clean PCPNet models: Fandisk, Bunny, Dragon, Armadillo, Boxunion |
| [`paper/`](paper) | Published article (PDF, CC BY 4.0) |
| [`figures/`](figures) | Figures from the article |
| [`citation/`](citation) | BibTeX, RIS, EndNote and CSL-JSON records |
| [`DATASET.md`](DATASET.md) | Data source and benchmark protocol |

## Frequently asked questions

**Does NABNP need training or a GPU?**
No. It is a geometric filter that runs on the CPU with NumPy and SciPy.

**How long does it take?**
In the article it averaged 4.64 s on the eight full-resolution test cases. Runtime depends on the number of points and the computer.

**Does it remove outliers?**
It reduces their effect at ratios up to 5% but does not delete points. For heavier contamination, remove outliers first.

**May I share the article PDF?**
Yes. The article is open access under CC BY 4.0, which allows sharing and adaptation with attribution.

## Türkçe özet

Bu depo, *Applied Sciences* dergisinde yayımlanan makalenin Python kodunu ve test verilerini içerir. NABNP, 3B nokta bulutlarındaki gürültüyü keskin kenarları ve ince yapıları koruyarak azaltan bir yöntemdir. Eğitim verisi veya ekran kartı gerektirmez. Her noktanın çevresindeki gürültü düzeyini kestirir ve düzeltmenin gücünü buna göre ayarlar. Yöntem, 65 senaryo ve model birleşiminin 44'ünde en düşük Chamfer mesafesini, 57'sinde en düşük HD95 değerini vermiştir. Üstünlüğü en yüksek gürültü düzeylerinde ve %10 aykırı noktada azalır.

Kodu veya sonuçları kullanırsanız lütfen makaleye atıf yapın: [atıf biçimleri](#how-to-cite), [DOI: 10.3390/app16136635](https://doi.org/10.3390/app16136635).

## License

- **Code:** [MIT](LICENSE).
- **Article and figures** (`paper/`, `figures/`): © 2026 by the authors, licensee MDPI, Basel, Switzerland. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Benchmark models** (`data/pcpnet_clean/`): from [PCPNet](https://github.com/paulguerrero/pcpnet), see [its license](data/pcpnet_clean/LICENSE-PCPNet.txt). Please also cite [Guerrero et al. (2018)](https://doi.org/10.1111/cgf.13343) when you use them.

Questions and bug reports are welcome in [Issues](https://github.com/Aekarkinli/Noise-Adaptive-Bilateral-Normal-Projection-NABNP-Point-Cloud-Denoising/issues).
