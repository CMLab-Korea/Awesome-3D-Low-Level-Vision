# Awesome-3D-Low Level Vision
###  <img src="./imgs/icon.png" width="20" style="vertical-align: middle;"> R<sup>3</sup>eVision: A Survey on Robust Rendering, Restoration, and Enhancement for 3D Low-Level Vision

[![awesome](https://img.shields.io/badge/awesome-yes-critical?style=flat&logo=awesome-lists&labelColor=purple)](https://github.com/sindresorhus/awesome)
[![Visitors](https://visitor-badge.laobi.icu/badge?page_id=CMLab-Korea.Awesome-3D-Low-Level-Vision)](https://github.com/CMLab-Korea/Awesome-3D-Low-Level-Vision)
[![arXiv](https://img.shields.io/badge/arXiv-Preprint-b31b1b.svg)](https://arxiv.org/abs/2506.16262)
[![GitHub Repo stars](https://img.shields.io/github/stars/CMLab-Korea/Awesome-3D-Low-Level-Vision?style=social)](https://github.com/CMLab-Korea/Awesome-3D-Low-Level-Vision/stargazers)

This repository provides a curated collection of papers, benchmarks, and resources accompanying our survey.

**"R<sup>3</sup>eVision: A Survey on Robust Rendering, Restoration, and Enhancement for 3D Low-Level Vision"** (arXiv2025).

> 📝 **Authors**: Weeyoung Kwon<sup>1</sup>, Jeahun Sung<sup>2</sup>, Minkyu Jeon<sup>3</sup>, Chanho Eom<sup>1</sup>, and Jihyong Oh<sup>2†</sup>

> 🎓 **Institution**: </br>
> * <sup>1</sup> Department of Metaverse Convergence, GSAIM, **Chung-Ang University** </br>
> * <sup>2</sup> Department of Imaging Science, GSAIM, **Chung-Ang University** </br>
> * <sup>3</sup> Department of Computer Science, **Princeton University**

---

## 📘 Abstract

Neural rendering methods such as Neural Radiance Fields (NeRF) and 3D Gaussian Splatting (3DGS) have achieved significant progress in photorealistic 3D scene reconstruction and novel view synthesis. However, most existing models assume clean and high-resolution (HR) multi-view inputs, which limits their robustness under real-world degradations such as noise, blur, low-resolution (LR), and weather-induced artifacts. To address these limitations, the emerging field of 3D Low-Level Vision (3D LLV) extends classical 2D Low-Level Vision tasks including super-resolution (SR), deblurring, weather degradation removal, restoration, and enhancement into the 3D spatial domain. This survey, referred to as R3eVision, provides a comprehensive overview of robust rendering, restoration, and enhancement for 3D LLV by formalizing the degradation-aware rendering problem and identifying key challenges related to spatio-temporal consistency and ill-posed optimization. Recent methods that integrate LLV into neural rendering frameworks are categorized to illustrate how they enable high-fidelity 3D reconstruction under adverse conditions. Application domains such as autonomous driving, AR/VR, and robotics are also discussed, where reliable 3D perception from degraded inputs is critical. By reviewing representative methods, datasets, and evaluation protocols, this work positions 3D LLV as a fundamental direction for robust 3D content generation and scene-level reconstruction in real-world environments. We maintain an up-to-date project page: https://github.com/CMLab-Korea/Awesome-3D-Low-Level-Vision.


---

## 📚 Contents

- [📣 News](#-news)
- [🔖 Citation](#-citation)
- [Paper Taxonomy](#paper-taxonomy)
- [🔍 Survey Paper](#-survey-paper)
- [📄 Paper List](#-paper-list)
- [📊 Experimental Setup](#5-experimental-setup)

---

## 📣 News
- 📌 2026-12: Expanded the paper list and organized methods by restoration task and observation conditions.
- 📌 2026-09: ECCV 2026 papers updated.
- 📌 2026-04: CVPR 2026 papers updated.
- 📌 2026-02: ICLR 2026 papers updated.
- 📌 2026-01: AAAI 2026 papers updated.
- 📌 2025-06: Paper released to ArXiv.
- 🚀 2025-05: Repository initialized.

---

## 🔖 Citation

If you find this survey helpful, please consider citing us:

```citation
@article{Kwon2025R3eVision,
  title={R3eVision: A Survey on Robust Rendering, Restoration, and Enhancement for 3D Low-Level Vision},
  author={Kwon, Weeyoung and Sung, Jeahun and Jeon, Minkyu and Eom, Chanho and Oh, Jihyong},
  journal={arXiv preprint arXiv:2506.16262},
  year={2025}
}
```
---

## 🧩 Community Contribution

We welcome contributions from the 3D LLV research community!

If you have a new method, dataset, or related resource that fits within the scope of this 3D LLV repository, please feel free to submit a pull request (PR) with the following:

A brief description of your method/resource

Relevant links (e.g., arXiv, project page, code)

Suggested placement (e.g., under “4.2. Deblurring”)

Our maintainers will review your submission and merge it if appropriate. We hope this page will grow into a collaborative hub for 3D Low-Level Vision (3D LLV) research, covering topics such as degradation-aware rendering, neural field restoration, and robust 3D reconstruction under real-world conditions.

---

## Paper Taxonomy

[![3D Low-Level Vision taxonomy tree generated from the paper tables](imgs/paper_taxonomy.svg)](imgs/paper_taxonomy.svg)

---

## 🔍 Survey Paper

You can find the preprint of our survey here:  
📄 [arXiv:2506.16262](https://arxiv.org/abs/2506.16262)


---

## 📄 Paper List

We maintain this collection through ongoing literature searches, including GPT-assisted discovery of candidate papers. The tables group methods by their principal restoration task and the observation conditions evaluated in each paper.

[Super-Resolution](#41-super-resolution) | [Deblurring](#42-deblurring) | [Adverse Weather](#43-adverse-weather) | [Low-Light Enhancement](#44-low-light-enhancement) | [Restoration](#45-restoration)

## 4. Low-Level Vision for Robust 3D Rendering

### 4.1. Super-Resolution

#### 4.1.1. High-resolution views from low-resolution observations

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://doi.org/10.1145/3503161.3547808">NeRF-SR: High-Quality Neural Radiance Fields using Supersampling</a></td><td>ACM MM</td><td>2022</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2212.04666">Neural Volume Super-Resolution</a></td><td>arXiv</td><td>2022</td><td>Feature-plane radiance field</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2023/html/Yoon_Cross-Guided_Optimization_of_Radiance_Fields_With_Multi-View_Image_Super-Resolution_for_CVPR_2023_paper.html">Cross-Guided Optimization of Radiance Fields With Multi-View Image Super-Resolution for High-Resolution Novel View Synthesis</a></td><td>CVPR</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2023/html/Huang_RefSR-NeRF_Towards_High_Fidelity_and_Super_Resolution_View_Synthesis_CVPR_2023_paper.html">RefSR-NeRF: Towards High Fidelity and Super Resolution View Synthesis</a></td><td>CVPR</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2024/html/Lee_DiSR-NeRF_Diffusion-Guided_View-Consistent_Super-Resolution_NeRF_CVPR_2024_paper.html">DiSR-NeRF: Diffusion-Guided View-Consistent Super-Resolution NeRF</a></td><td>CVPR</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2406.10111">GaussianSR: 3D Gaussian Super-Resolution with 2D Diffusion Priors</a></td><td>arXiv</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2404.10318v1">SRGS: Super-Resolution 3D Gaussian Splatting</a></td><td>arXiv</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://ieeexplore.ieee.org/abstract/document/10742507">Super-NeRF: View-consistent Detail Generation for NeRF super-resolution</a></td><td>TVCG</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2410.02571">SuperGS: Super-Resolution 3D Gaussian Splatting Enhanced by Variational Residual Features and Uncertainty-Augmented Learning</a></td><td>arXiv</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://doi.org/10.1016/j.neucom.2024.127714">ZS-SRT: An Efficient Zero-Shot Super-Resolution Training Method for Neural Radiance Fields</a></td><td>Neurocomputing</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2508.04090">Bridging Diffusion Models and 3D Representations: A 3D Consistent Super-Resolution Framework</a></td><td>ICCV</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2512.15048">MVGSR: Multi-View Consistent 3D Gaussian Super-Resolution via Epipolar Guidance</a></td><td>arXiv</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/html/Wan_S2Gaussian_Sparse-View_Super-Resolution_3D_Gaussian_Splatting_CVPR_2025_paper.html">S2Gaussian: Sparse-View Super-Resolution 3D Gaussian Splatting</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://ojs.aaai.org/index.php/AAAI/article/view/32458">Sequence Matters: Harnessing Video Models in 3D Super-Resolution</a></td><td>AAAI</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2508.16467">Arbitrary-Scale 3D Gaussian Super-Resolution</a></td><td>AAAI</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2605.24964">ConFi-GS Confidence-Guided High-Frequency Injection for 3D Gaussian Splatting Super-Resolution</a></td><td>arXiv</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2603.20128">Generalizable NGP-SR: Generalizable Neural Radiance Fields Super-Resolution via Neural Graph Primitives</a></td><td>arXiv</td><td>2026</td><td>NeRF</td></tr>
<tr><td><a href="https://www.mdpi.com/2079-9292/15/16/3648">High-Resolution Novel View Synthesis from Low-Resolution Event Streams</a></td><td>Electronics</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2511.22233">IE-SRGS: An Internal-External Knowledge Fusion Framework for High-Fidelity 3D Gaussian Splatting Super-Resolution</a></td><td>AAAI</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2602.24020">SR3R: Rethinking Super-Resolution 3D Reconstruction With Feed-Forward Gaussian Splatting</a></td><td>CVPR</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2511.12040">SRSplat: Feed-Forward Super-Resolution Gaussian Splatting from Sparse Multi-View Images</a></td><td>AAAI</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Asthana_SplatSuRe_Selective_Super-Resolution_for_Multi-view_Consistent_3D_Gaussian_Splatting_CVPR_2026_paper.pdf">SplatSuRe: Selective Super-Resolution for Multi-view Consistent 3D Gaussian Splatting</a></td><td>CVPR</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12210.pdf">SupIR-GS: Thermal Infrared Super-Resolution Novel View Synthesis with Imaging-Calibrated 3D Gaussian Splatting</a></td><td>ECCV</td><td>2026</td><td>3DGS</td></tr>
</tbody>
</table>

### 4.2. Deblurring

#### 4.2.1. Motion blur

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2023/html/Wang_BAD-NeRF_Bundle_Adjusted_Deblur_Neural_Radiance_Fields_CVPR_2023_paper.html">BAD-NeRF: Bundle Adjusted Deblur Neural Radiance Fields</a></td><td>CVPR</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://ieeexplore.ieee.org/abstract/document/10028738">E-NeRF: Neural Radiance Fields from a Moving Event Camera</a></td><td>RA-L</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/ICCV2023/html/Qi_E2NeRF_Event_Enhanced_Neural_Radiance_Fields_from_Blurry_Images_ICCV_2023_paper.html">E2NeRF: Event Enhanced Neural Radiance Fields from Blurry Images</a></td><td>ICCV</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/ICCV2023/html/Lee_ExBluRF_Efficient_Radiance_Fields_for_Extreme_Motion_Blurred_Images_ICCV_2023_paper.html">ExBluRF: Efficient Radiance Fields for Extreme Motion Blurred Images</a></td><td>ICCV</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2403.11831">BAD-Gaussians: Bundle Adjusted Deblur Gaussian Splatting</a></td><td>ECCV</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/04596.pdf">BeNeRF: Neural Radiance Fields from a Single Blurry Image and Event Stream</a></td><td>ECCV</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2404.11358">DeblurGS: Gaussian Splatting for Camera Motion Blur</a></td><td>arXiv</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2024/html/Sun_DyBluRF_Dynamic_Neural_Radiance_Fields_from_Blurry_Monocular_Video_CVPR_2024_paper.html">DyBluRF: Dynamic Neural Radiance Fields from Blurry Monocular Video</a></td><td>CVPR</td><td>2024</td><td>Radiance field</td></tr>
<tr><td><a href="https://arxiv.org/abs/2407.13520">EaDeblur-GS: Event assisted 3D Deblur Reconstruction with Gaussian Splatting</a></td><td>arXiv</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://github.com/SpectacularAI/3dgs-deblur">Gaussian Splatting on the Move: Blur and Rolling Shutter Compensation for Natural Camera Motion</a></td><td>ECCV</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2024/html/Cannici_Mitigating_Motion_Blur_in_Neural_Radiance_Fields_with_Events_and_CVPR_2024_paper.html">Mitigating Motion Blur in Neural Radiance Fields with Events and Frames</a></td><td>CVPR</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/html/Lu_BARD-GS_Blur-Aware_Reconstruction_of_Dynamic_Scenes_via_Gaussian_Splatting_CVPR_2025_paper.html">BARD-GS: Blur-Aware Reconstruction of Dynamic Scenes via Gaussian Splatting</a></td><td>CVPR</td><td>2025</td><td>Gaussian scene</td></tr>
<tr><td><a href="https://doi.org/10.1145/3746027.3755449">BSGS: Bi-stage 3D Gaussian Splatting for Camera Motion Deblurring</a></td><td>ACM MM</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/ICCV2025/papers/Lee_CoMoGaussian_Continuous_Motion-Aware_Gaussian_Splatting_from_Motion-Blurred_Images_ICCV_2025_paper.pdf">CoMoGaussian: Continuous Motion-Aware Gaussian Splatting from Motion-Blurred Images</a> (<a href="https://arxiv.org/abs/2407.03923">CRiM-GS preprint</a>)</td><td>ICCV</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/html/Lee_DiET-GS_Diffusion_Prior_and_Event_Stream-Assisted_Motion_Deblurring_3D_Gaussian_CVPR_2025_paper.html">DiET-GS: Diffusion Prior and Event Stream-Assisted Motion Deblurring 3D Gaussian Splatting</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/papers/Kumar_DynaMoDe-NeRF_Motion-aware_Deblurring_Neural_Radiance_Field_for_Dynamic_Scenes_CVPR_2025_paper.pdf">DynaMoDe-NeRF: Motion-aware Deblurring Neural Radiance Field for Dynamic Scenes</a></td><td>CVPR</td><td>2025</td><td>HexPlane</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/ICCV2025/papers/Yu_EvaGaussians_Event_Stream_Assisted_Gaussian_Splatting_from_Blurry_Images_ICCV_2025_paper.pdf">EvaGaussians: Event Stream Assisted Gaussian Splatting from Blurry Images</a></td><td>ICCV</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://www.nature.com/articles/s41598-025-88614-z">MBS-NeRF: reconstruction of sharp neural radiance fields from motion-blurred sparse images</a></td><td>Scientific Reports</td><td>2025</td><td>NeRF</td></tr>
<tr><td><a href="https://ieeexplore.ieee.org/abstract/document/11017407">MoBluRF: Motion Deblurring Neural Radiance Fields for Blurry Monocular Video</a></td><td>TPAMI</td><td>2025</td><td>Radiance field</td></tr>
<tr><td><a href="https://pure.kaist.ac.kr/en/publications/splat-based-3d-scene-reconstruction-with-extreme-motion-blur/">Splat-based 3D Scene Reconstruction with Extreme Motion-blur</a></td><td>ICCV</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2608.10345">CasDeblurGS: Cascaded 2D-to-3D Multi-View Consistency for 3D Gaussian Splatting from Two Blurry Images</a></td><td>ECCV Workshops</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://ojs.aaai.org/index.php/AAAI/article/download/38047/42009">Deblur4DGS: 4D Gaussian Splatting from Blurry Monocular Video</a></td><td>AAAI</td><td>2026</td><td>Gaussian scene</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Liao_MSCD-GS_Motion-Separated_Cooperative_Deblurring_Dynamic_Reconstruction_via_Gaussian_Splatting_CVPR_2026_paper.pdf">MSCD-GS: Motion-Separated Cooperative Deblurring Dynamic Reconstruction via Gaussian Splatting</a></td><td>CVPR</td><td>2026</td><td>Dynamic GS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2504.15122">MoBGS: Motion Deblurring Dynamic 3D Gaussian Splatting for Blurry Monocular Video</a></td><td>AAAI</td><td>2026</td><td>Gaussian scene</td></tr>
<tr><td><a href="https://arxiv.org/abs/2411.16758">Motion-Aware Animatable Gaussian Avatars Deblurring</a></td><td>CVPR</td><td>2026</td><td>Gaussian avatar</td></tr>
</tbody>
</table>

#### 4.2.2. Defocus blur

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://arxiv.org/abs/2208.00945">DoF-NeRF: Depth-of-Field Meets Neural Radiance Fields</a></td><td>ACM MM</td><td>2022</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2407.05586">Dynamic Neural Radiance Field From Defocused Monocular Video</a></td><td>ECCV</td><td>2024</td><td>Dynamic NeRF</td></tr>
<tr><td><a href="https://link.springer.com/article/10.1007/s00371-024-03507-y">NeRF-FF: a plug-in method to mitigate defocus blur for runtime optimized neural radiance fields</a></td><td>The Visual Computer (online)</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://doi.org/10.1109/WACV57701.2024.00367">Sharp-NeRF: Grid-based Fast Deblurring Neural Radiance Fields Using Sharpness Prior</a></td><td>WACV</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/html/Lee_CoCoGaussian_Leveraging_Circle_of_Confusion_for_Gaussian_Splatting_from_Defocused_CVPR_2025_paper.html">CoCoGaussian: Leveraging Circle of Confusion for Gaussian Splatting from Defocused Images</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_DOF-GS_Adjustable_Depth-of-Field_3D_Gaussian_Splatting_for_Post-Capture_Refocusing_Defocus_CVPR_2025_paper.pdf">DOF-GS: Adjustable Depth-of-Field 3D Gaussian Splatting for Post-Capture Refocusing, Defocus Rendering and Blur Removal</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://onlinelibrary.wiley.com/doi/10.1002/cav.70045">DTGS: Defocus‐Tolerant View Synthesis Using Gaussian Splatting</a></td><td>Computer Animation and Virtual Worlds</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2504.16636">Dual-Camera All-in-Focus Neural Radiance Fields</a></td><td>TPAMI</td><td>2025</td><td>NeRF</td></tr>
<tr><td><a href="https://doi.org/10.1016/j.imavis.2025.105876">MVD-NeRF: Multi-View Deblurring Neural Radiance Fields from Defocused Images</a></td><td>Image and Vision Computing</td><td>2026</td><td>NeRF</td></tr>
<tr><td><a href="https://sa2026.conference-schedule.org/presentation/?id=tcom_133&amp;sess=sess195">Macro3DGS: Sharp 3D Gaussian Splatting of Macro-Scale Subjects from Sparse Focal Slices</a></td><td>SIGGRAPH Asia (Technical Communications)</td><td>2026</td><td>3DGS</td></tr>
</tbody>
</table>

#### 4.2.3. Motion and defocus blur

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2022/html/Ma_Deblur-NeRF_Neural_Radiance_Fields_From_Blurry_Images_CVPR_2022_paper.html">Deblur-NeRF: Neural Radiance Fields From Blurry Images</a></td><td>CVPR</td><td>2022</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2023/html/Lee_DP-NeRF_Deblurred_Neural_Radiance_Field_With_Physical_Scene_Priors_CVPR_2023_paper.html">DP-NeRF: Deblurred Neural Radiance Field With Physical Scene Priors</a></td><td>CVPR</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://ojs.aaai.org/index.php/AAAI/article/download/25295/25067">PDRF: Progressively Deblurring Radiance Field for Fast Scene Reconstruction from Blurry Images</a></td><td>AAAI</td><td>2023</td><td>Voxel field</td></tr>
<tr><td><a href="https://link.springer.com/chapter/10.1007/978-3-031-72989-8_17">BAGS: Blur Agnostic Gaussian Splatting Through Multi-scale Kernel Modeling</a></td><td>ECCV</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07539.pdf">Deblurring 3D Gaussian Splatting</a></td><td>ECCV</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2510.10691">Dynamic Gaussian Splatting from Defocused and Motion-blurred Monocular Videos</a></td><td>NeurIPS</td><td>2025</td><td>Dynamic GS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/html/Choi_Exploiting_Deblurring_Networks_for_Radiance_Fields_CVPR_2025_paper.html">Exploiting Deblurring Networks for Radiance Fields</a></td><td>CVPR</td><td>2025</td><td>Plenoxels / 3DGS</td></tr>
<tr><td><a href="https://doi.org/10.1016/j.visinf.2025.100270">Unified 3D Gaussian splatting for motion and defocus blur reconstruction</a></td><td>Visual Informatics</td><td>2025</td><td>3DGS</td></tr>
</tbody>
</table>

### 4.3. Adverse Weather

#### 4.3.1. Fog and haze

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://arxiv.org/abs/2304.11448">Dehazing-NeRF: Neural Radiance Fields from Hazy Images</a></td><td>arXiv</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/ICCV2023/html/Ramazzina_ScatterNeRF_Seeing_Through_Fog_with_Physically-Based_Inverse_Neural_Rendering_ICCV_2023_paper.html">ScatterNeRF: Seeing Through Fog with Physically-Based Inverse Neural Rendering</a></td><td>ICCV</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://ieeexplore.ieee.org/abstract/document/10550844">DehazeNeRF: Multiple Image Haze Removal and 3D Shape Reconstruction using Neural Radiance Fields</a></td><td>3DV</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2501.03659">DehazeGS: Seeing Through Fog with 3D Gaussian Splatting</a></td><td>AAAI</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://doi.org/10.1109/TVCG.2026.3718034">DehazePhys-NeRF: Neural Radiance Fields for Dehazing With Physical Priors</a></td><td>TVCG</td><td>2026</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2609.11223">Tri-DehazeGS: Scene–Medium Decoupled Gaussian Splatting with Transmittance-Aware Optimization</a></td><td>arXiv</td><td>2026</td><td>3DGS</td></tr>
</tbody>
</table>

#### 4.3.2. Precipitation and mixed weather

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://ieeexplore.ieee.org/abstract/document/10609981">DerainNeRF: 3D Scene Estimation with Adhesive Waterdrop Removal</a></td><td>ICRA</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://ojs.aaai.org/index.php/AAAI/article/view/32592">DeRainGS: Gaussian Splatting for Enhanced Scene Reconstruction in Rainy Environments</a></td><td>AAAI</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2412.18862">WeatherGS: 3D Scene Reconstruction in Adverse Weather Conditions via Gaussian Splatting</a></td><td>ICRA</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://ijcai.org/proceedings/2026/120">MeteGS: Meteorology-Guided Gaussian Splatting for Scene Rendering and Recovery in Adverse Weather Conditions</a></td><td>IJCAI</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Li_NimbusGS_Unified_3D_Scene_Reconstruction_under_Hybrid_Weather_CVPR_2026_paper.pdf">NimbusGS: Unified 3D Scene Reconstruction under Hybrid Weather</a></td><td>CVPR</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2608.02191">DerainSplat: Feed-Forward Clean 3D Gaussian Splatting from Sparse Rainy Views</a></td><td>AAAI (accepted)</td><td>2027</td><td>3DGS</td></tr>
</tbody>
</table>

### 4.4. Low-Light Enhancement

#### 4.4.1. Low-light observations

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2022/html/Mildenhall_NeRF_in_the_Dark_High_Dynamic_Range_View_Synthesis_From_CVPR_2022_paper.html">NeRF in the Dark: High Dynamic Range View Synthesis From Noisy Raw Images</a></td><td>CVPR</td><td>2022</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/ICCV2023/html/Wang_Lighting_up_NeRF_via_Unsupervised_Decomposition_and_Enhancement_ICCV_2023_paper.html">Lighting up NeRF via Unsupervised Decomposition and Enhancement</a></td><td>ICCV</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://link.springer.com/article/10.1007/s11042-024-19699-3">Ambient-NeRF: light train enhancing neural radiance fields in low-light conditions with ambient-illumination</a></td><td>Multimedia Tools and Applications</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://onlinelibrary.wiley.com/doi/full/10.1111/cgf.15213">Gaussian in the Dark: Real-Time View Synthesis From Inconsistent Dark Images Using Gaussian Splatting</a></td><td>Computer Graphics Forum</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2403.13337">Learning Novel View Synthesis from Heterogeneous Low-light Captures</a></td><td>arXiv</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://link.springer.com/chapter/10.1007/978-3-031-72913-3_18">Leveraging Thermal Modality to Enhance Reconstruction in Low-Light Conditions</a></td><td>ECCV</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://proceedings.nips.cc/paper_files/paper/2024/hash/92dd1adab39f362046f99dfe3c39d90f-Abstract-Conference.html">Lighting Every Darkness with 3DGS: Fast Training and Real-Time Rendering for HDR View Synthesis</a></td><td>NeurIPS</td><td>2024</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2511.13011">Beyond Darkness: Thermal-Supervised 3D Gaussian Splatting for Low-Light Novel View Synthesis</a></td><td>arXiv</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://ojs.aaai.org/index.php/AAAI/article/view/32842">Bright-NeRF: Brightening Neural Radiance Field with Color Restoration from Low-Light RAW Images</a></td><td>AAAI</td><td>2025</td><td>NeRF</td></tr>
<tr><td><a href="https://www.sciencedirect.com/science/article/pii/S0097849325000500">GloNeRF: Boosting NeRF capabilities and multi-view consistency in low-light environments</a></td><td>Computers &amp; Graphics</td><td>2025</td><td>NeRF</td></tr>
<tr><td><a href="https://doi.org/10.1145/3746027.3755375">LL-Gaussian: Low-Light Scene Reconstruction and Enhancement via Gaussian Splatting for Novel View Synthesis</a></td><td>ACM MM</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://ieeexplore.ieee.org/document/10888468">LLGS: Illuminating Gaussian Splatting via absorptance Modulation</a></td><td>ICASSP</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2503.18640">LLGS: Unsupervised Gaussian Splatting for Image Enhancement and Reconstruction in Pure Dark Environment</a></td><td>ICRA</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2511.09818">Lumos3D: A Single-Forward Framework for Low-Light 3D Scene Restoration</a></td><td>arXiv</td><td>2025</td><td>Feed-forward 3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2507.03976">Robust Low-light Scene Restoration via Illumination Transition</a></td><td>ICCV</td><td>2025</td><td>Radiance field</td></tr>
<tr><td><a href="https://arxiv.org/abs/2605.26629">DelowlightSplat: Feed-Forward Gaussian Splatting for Lowlight 3D Scene Reconstruction</a></td><td>arXiv</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2604.24053">Light &#x27;em Up: Enabling Few-Shot Low-Light 3D Gaussian Splatting with Multi-Scale Explicit Retinex Illumination Decoupling</a></td><td>arXiv</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://www.sciencedirect.com/science/article/abs/pii/S0925231226000317">LowLight-NeRF: A novel framework for high-fidelity neural rendering in challenging low-light</a></td><td>Neurocomputing</td><td>2026</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2026/html/Kumar_L2DGS_Low-Light_Dynamic_Gaussian_Splatting_CVPR_2026_paper.html">L²DGS: Low-Light Dynamic Gaussian Splatting</a></td><td>CVPR</td><td>2026</td><td>4DGS</td></tr>
<tr><td><a href="https://advanced.onlinelibrary.wiley.com/doi/10.1002/aisy.202501258">NIRGB‐GS: Near‐Infrared Assisted Low‐Light Scene Reconstruction and Enhancement via Gaussian Splatting</a></td><td>Advanced Intelligent Systems</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2609.12682">NOVA-GS: Noise-Aware View-Consistent Gaussian Splatting for Low-Light Novel View Synthesis</a></td><td>CVPR Workshops (3D4S)</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2611.13280">RetinexGS: Retinex-Inspired Gaussian Splatting for Low-Light RAW Reconstruction</a></td><td>arXiv</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Yan_eRetinexGS_Retinex_Modeling_for_Low-Light_Scene_Enhancement_via_Event_Streams_CVPR_2026_paper.pdf">eRetinexGS: Retinex Modeling for Low-Light Scene Enhancement via Event Streams and 3D Gaussian Splatting</a></td><td>CVPR</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://proceedings.neurips.cc/paper_files/paper/2024/hash/aca97732e30bcf1303bc22ac3924fd16-Abstract-Conference.html">From Chaos to Clarity: 3DGS in the Dark</a></td><td>NeurIPS</td><td>2024</td><td>3DGS</td></tr>
</tbody>
</table>

#### 4.4.2. Low light with camera shake

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://proceedings.neurips.cc/paper_files/paper/2024/hash/c69465280855cfe25d566e359da140c1-Abstract-Conference.html">LuSh-NeRF: Lighting up and Sharpening NeRFs for Low-light Scenes</a></td><td>NeurIPS</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2603.08133">Fast Low-light Enhancement and Deblurring for 3D Dark Scenes</a></td><td>ICASSP</td><td>2026</td><td>3DGS</td></tr>
</tbody>
</table>

#### 4.4.3. Underexposure and overexposure

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://ojs.aaai.org/index.php/AAAI/article/view/27908">Aleth-NeRF: Illumination Adaptive NeRF with Concealing Field Assumption</a></td><td>AAAI</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/papers/Zhou_LITA-GS_Illumination-Agnostic_Novel_View_Synthesis_via_Reference-Free_3D_Gaussian_Splatting_CVPR_2025_paper.pdf">LITA-GS: Illumination-Agnostic Novel View Synthesis via Reference-Free 3D Gaussian Splatting and Physical Priors</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/papers/Cui_Luminance-GS_Adapting_3D_Gaussian_Splatting_to_Challenging_Lighting_Conditions_with_CVPR_2025_paper.pdf">Luminance-GS: Adapting 3D Gaussian Splatting to Challenging Lighting Conditions with View-Adaptive Curve Adjustment</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://ojs.aaai.org/index.php/AAAI/article/view/32963">Physical-aware Neural Radiance Fields for Efficient Exposure Correction</a></td><td>AAAI</td><td>2025</td><td>NeRF</td></tr>
<tr><td><a href="https://www.sciencedirect.com/science/article/pii/S095070512600657X">ExposureGS: Illumination-aware Gaussian splatting for sparse-view 3D exposure correction</a></td><td>Knowledge-Based Systems</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Zeng_Physically_Inspired_Gaussian_Splatting_for_HDR_Novel_View_Synthesis_CVPR_2026_paper.pdf">Physically Inspired Gaussian Splatting for HDR Novel View Synthesis</a></td><td>CVPR</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_GaussHDR_High_Dynamic_Range_Gaussian_Splatting_via_Learning_Unified_3D_CVPR_2025_paper.pdf">GaussHDR: High Dynamic Range Gaussian Splatting via Learning Unified 3D and 2D Local Tone Mapping</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
</tbody>
</table>

### 4.5. Restoration

#### 4.5.1. Underwater restoration

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://arxiv.org/abs/2304.07743">SeaThru-NeRF: Neural Radiance Fields in Scattering Media</a></td><td>CVPR</td><td>2023</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2411.16172">U2NeRF: Unsupervised Underwater Image Restoration and Neural Radiance Fields</a></td><td>ICLR Tiny Papers</td><td>2024</td><td>Generalizable NeRF</td></tr>
<tr><td><a href="https://ieeexplore.ieee.org/document/11128502">SeaSplat: Representing Underwater Scenes with 3D Gaussian Splatting and a Physically Grounded Image Formation Model</a></td><td>ICRA</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://openaccess.thecvf.com/content/WACV2025/papers/Wang_UW-GS_Distractor-Aware_3D_Gaussian_Splatting_for_Enhanced_Underwater_Scene_Reconstruction_WACV_2025_paper.pdf">UW-GS: Distractor-Aware 3D Gaussian Splatting for Enhanced Underwater Scene Reconstruction</a></td><td>WACV</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://water-splatting.github.io/">WaterSplatting: Fast Underwater 3D Scene Reconstruction Using Gaussian Splatting</a></td><td>3DV</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2601.19753">WaterClear-GS: Optical-Aware Gaussian Splatting for Underwater Reconstruction and Restoration</a></td><td>arXiv</td><td>2026</td><td>3DGS</td></tr>
</tbody>
</table>

#### 4.5.2. Denoising

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://www.mdpi.com/1424-8220/26/2/651">Denoise-GS: Self-Supervised Denoising for Sparse-View 3D Gaussian Splatting</a></td><td>Sensors</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2603.09291">DenoiseSplat: Feed-Forward Gaussian Splatting for Noisy 3D Scene Reconstruction</a></td><td>arXiv</td><td>2026</td><td>Feed-forward 3DGS</td></tr>
</tbody>
</table>

#### 4.5.3. Multiple degradation families or joint restoration

<table>
<thead><tr><th>Title</th><th>Publication</th><th>Year</th><th>Scene representation</th></tr></thead>
<tbody>
<tr><td><a href="https://link.springer.com/chapter/10.1007/978-3-031-72855-6_10">RaFE: Generative Radiance Fields Restoration</a></td><td>ECCV</td><td>2024</td><td>Tri-plane field</td></tr>
<tr><td><a href="https://arxiv.org/abs/2401.03257">RustNeRF: Robust Neural Radiance Field with Low-Quality Images</a></td><td>arXiv</td><td>2024</td><td>NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2411.11691">Towards Degradation-Robust Reconstruction in Generalizable NeRF</a></td><td>arXiv</td><td>2024</td><td>Generalizable NeRF</td></tr>
<tr><td><a href="https://arxiv.org/abs/2510.22161">I2-NeRF: Learning Neural Radiance Fields Under Physically-Grounded Media Interactions</a></td><td>NeurIPS</td><td>2025</td><td>NeRF</td></tr>
<tr><td><a href="https://doi.org/10.1109/CVPR52734.2025.01044">RestorGS: Depth-aware Gaussian Splatting for Efficient 3D Scene Restoration</a></td><td>CVPR</td><td>2025</td><td>3DGS</td></tr>
<tr><td><a href="https://www.sciencedirect.com/science/article/abs/pii/S0031320325009653">GC-GS: Gradient control Gaussian splatting with various image degradation</a></td><td>Pattern Recognition</td><td>2026</td><td>3DGS</td></tr>
<tr><td><a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/5cfdd20216dc20e50379a00a83608b0b-Abstract-Conference.html">ReSplat: Degradation-agnostic Feed-forward Gaussian Splatting via Self-guided Residual Diffusion</a></td><td>ICLR</td><td>2026</td><td>Feed-forward 3DGS</td></tr>
<tr><td><a href="https://arxiv.org/abs/2601.15475">Seeing through Light and Darkness: Sensor-Physics Grounded Deblurring HDR NeRF from Single-Exposure Images and Events</a></td><td>CVPR</td><td>2026</td><td>NeRF</td></tr>
<tr><td><a href="https://www.sciencedirect.com/science/article/pii/S0925231226022356">Uncertainty-guided neural radiance fields against diverse degradation factors</a></td><td>Neurocomputing</td><td>2026</td><td>NeRF</td></tr>
</tbody>
</table>

---

## 5. Experimental Setup

## 📊 5.1. Datasets & Benchmarks 

We include commonly used datasets for evaluating 3D-LLV performance.

| **Dataset**              | Year | Type   | #Scenes | #Images     | Resolution     | Motion |
|--------------------------|------|--------|---------|-------------|----------------|--------|
| [DTU](https://roboimagedata.compute.dtu.dk/?page_id=36)| 2014 | `R`      | 124     | 49 or 64    | 1600 × 1200    | `S`  |
| [Tanks and Temples](https://www.tanksandtemples.org/)| 2017 | `R`      | 21      | 100–400     | 1920 × 1080    | `S`  |
| [Deep Blending](https://github.com/Phog/DeepBlending)| 2018 | `R`      | 19      | 12–418      | 1288 × 816     | `S`  |
| [LLFF](https://github.com/Fyusion/LLFF)| 2019 | `R`      | 8       | 20–62       | 6032 × 3024    | `S`  |
| [Stereo Blur Dataset](https://shangchenzhou.com/projects/stereoblur/)| 2019 | `R`      | 135     | Video       | 1280 × 720     | `D`  |
| [NeRF-synthetic](https://github.com/bmild/nerf)| 2020 | `S`      | 8       | 400         | 800 × 800      | `S`  |
| [BlendedMVS](https://github.com/YoYo000/BlendedMVS)| 2020 | `R`/`S`     | 113     | 150–200     | 2048 × 1536 | `S`  |
| [NSVF Synthetic](https://github.com/facebookresearch/NSVF)| 2020 | `S`       | 8       | 400         | 800 × 800     | `S`  |
| [HyperNeRF](https://hypernerf.github.io/)| 2021 | `R`/`S`     | 7       | Video       | 1920 × 1080 | `D`  |
| [Deblur-NeRF](https://github.com/limacv/Deblur-NeRF)| 2022 | `R`/`S`     | 31      | 27–53       | 600 × 400   | `D`  |
| [NeRF in the Dark](https://bmild.github.io/rawnerf/)| 2022 | `R`/`S`     | 5       | 25–200      | 6000 × 4000 | `S`  |
| [Mip-NeRF 360](https://jonbarron.info/mipnerf360/)| 2022 | `R`      | 9       | 100–330     | 4096 × 3286    | `S`  |
| [RTMV](https://github.com/antony-wu/rtmv)| 2022 | `R`      | 2000    | 150         | 1600 × 1600    | `S`  |
| [iPhone Dataset](https://github.com/apple/ml-hdrnet)| 2022 | `R`      | 14      | Video       | 720 × 960      | `D`  |
| [Objaverse](https://objaverse.allenai.org/)| 2023 | `S`       | 800K+   | 3D Object   | -             | `S`  |

* `Type`: Scene Type (`R`: Real, `S`:Synthetic)
* `Motion`: Motion Type (`S`: Static, `D`: Dynamic)
---

## 📈 5.2. Evaluation Metrics

This section summarizes commonly used and emerging metrics for evaluating the quality of 3D low-level vision results.

| Title                                                              | Publication (Venue / Journal)| Tags | Year |
| -------------------------------------------------------------      | -----------------------------| ---- | ---- |
| [PSNR](https://en.wikipedia.org/wiki/Peak_signal-to-noise_ratio)| - | Full-Reference | - |
| [SSIM](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=1284395)| IEEE TIP | Full-Reference | 2004 |
| [LPIPS](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_The_Unreasonable_Effectiveness_CVPR_2018_paper.html)| CVPR | Full-Reference | 2018 |
| [JLD](https://arxiv.org/abs/2610.05967)| arXiv | Full-Reference | 2026 |
| [BRISQUE](https://ieeexplore.ieee.org/abstract/document/6272356)| IEEE TIP | No-Reference | 2012 | 
| [NIQE](https://ieeexplore.ieee.org/document/6353522)| IEEE SPL | No-Reference | 2013 |
| [PIQE](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=7084843)| NCC | No-Reference | 2015 |
| [RankIQA](https://openaccess.thecvf.com/content_iccv_2017/html/Liu_RankIQA_Learning_From_ICCV_2017_paper.html)| ICCV | No-Reference | 2017 |
| [MetaIQA](https://openaccess.thecvf.com/content_CVPR_2020/html/Zhu_MetaIQA_Deep_Meta-Learning_for_No-Reference_Image_Quality_Assessment_CVPR_2020_paper.html)| CVPR | No-Reference | 2020 |
| [MUSIQ](https://openaccess.thecvf.com/content/ICCV2021/html/Ke_MUSIQ_Multi-Scale_Image_Quality_Transformer_ICCV_2021_paper.html)| ICCV | No-Reference | 2021 |
| [MANIQA](https://openaccess.thecvf.com/content/CVPR2022W/NTIRE/html/Yang_MANIQA_Multi-Dimension_Attention_Network_for_No-Reference_Image_Quality_Assessment_CVPRW_2022_paper.html)| CVPR | No-Reference | 2022 |
| [LIQE](https://arxiv.org/pdf/2303.14968)| CVPR | No-Reference | 2023 |
| [CLIP-IQA](https://github.com/IceClear/CLIP-IQA)| AAAi | No-Reference | 2023 |
| [tOF](https://dl.acm.org/doi/abs/10.1145/3386569.3392457) | CVPR | Temporal-Consistency | 2020 |
---

### 🆚 Full-reference Metric

These metrics compare each interpolated frame to its ground truth (GT) reference on a pixel level.

- <a href="https://en.wikipedia.org/wiki/Peak_signal-to-noise_ratio" target="_blank"><strong>PSNR (Peak Signal-to-Noise Ratio)</strong></a>
  <br> Measures reconstruction fidelity via Mean Squared Error (MSE).
  <br> 📌 Higher is better, but it often doesn't align with human perception, especially in high-frequency regions.

- <a href="https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=1284395" target="_blank"><strong>SSIM (Structural Similarity Index)</strong></a>
  <br> Compares luminance, contrast, and texture to evaluate structural similarity.
  <br> 📌 More perceptually aligned than PSNR. Higher SSIM indicates stronger similarity.

- <a href="https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_The_Unreasonable_Effectiveness_CVPR_2018_paper.html" target="_blank"><strong>LPIPS (Learned Perceptual Image Patch Similarity)</strong></a>
  <br>Measures perceptual similarity between image patches using deep network features (e.g., from VGG or AlexNet).
  <br>📌 Strong alignment with human perception but dependent on network backbone and training data.

---

### 📊 No-reference Metric

These metrics have been proposed to evaluate visual quality without requiring GT data.

* <a href="https://ieeexplore.ieee.org/abstract/document/6272356" target="_blank"><strong>BRISQUE (Blind/Referenceless Image Spatial Quality Evaluator)</strong></a>
  <br>Measures image quality by modeling natural scene statistics in the spatial domain.
  <br>📌 No-reference and fast, but less effective on unseen distortions.

* <a href="https://ieeexplore.ieee.org/document/6353522" target="_blank"><strong>NIQE (Naturalness Image Quality Evaluator)</strong></a>
  <br>A no-reference metric using statistical deviations from natural images. (Statistics approach)
  <br>📌 Lower NIQE implies higher natural image quality.  

* <a href="https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=7084843" target="_blank"><strong>PIQE</strong></a>
  <br>Predicts local perceptual quality with high resolution using patch-level IQA and perceptual index training.
  <br>📌 Provides fine-grained spatial quality maps; fast, heuristic-based, and perceptually motivated. 

* <a href="https://openaccess.thecvf.com/content_iccv_2017/html/Liu_RankIQA_Learning_From_ICCV_2017_paper.html" target="_blank"><strong>RankIQA</strong></a>
  <br>Trains deep networks to rank image quality by learning from relative comparisons, without requiring precise scores.
  <br>📌 Efficiently uses pairwise annotations; avoids subjective scoring bias.

* <a href="https://openaccess.thecvf.com/content_CVPR_2020/html/Zhu_MetaIQA_Deep_Meta-Learning_for_No-Reference_Image_Quality_Assessment_CVPR_2020_paper.html" target="_blank"><strong>MetaIQA</strong></a>
  <br>A meta-learning-based framework for NR-IQA, enabling fast adaptation to new distortion types.
  <br>📌 Generalizes better to unseen data but sensitive to meta-training setup.

* <a href="https://openaccess.thecvf.com/content/ICCV2021/html/Ke_MUSIQ_Multi-Scale_Image_Quality_Transformer_ICCV_2021_paper.html" target="_blank"><strong>MUSIQ (Multi-Scale Image Quality Transformer)</strong></a>
  <br>Uses a transformer architecture with multi-scale image patches to assess quality without reference.
  <br>📌 Strong performance across diverse datasets; transformer-based scalability.

* <a href="https://openaccess.thecvf.com/content/CVPR2022W/NTIRE/html/Yang_MANIQA_Multi-Dimension_Attention_Network_for_No-Reference_Image_Quality_Assessment_CVPRW_2022_paper.html" target="_blank"><strong>MANIQA</strong></a>
  <br>Applies a multi-dimension attention mechanism for NR-IQA using transformers and feature fusion.
  <br>📌 Excels in capturing complex distortions and perceptual attributes.

* <a href="https://arxiv.org/pdf/2303.14968" target="_blank"><strong>LIQE</strong></a>
  <br>Leverages alignment between image content and language descriptions for blind IQA via multitask learning.
  <br>📌 Novel paradigm with strong generalization to real-world image distributions.  

* <a href="https://github.com/IceClear/CLIP-IQA" target="_blank"><strong>CLIP-IQA</strong></a>
  <br> Utilizes CLIP's pretrained vision-language embedding to assess perceptual quality via text-image similarity.
  <br>📌 Integrates large-scale vision-language models for improved perceptual reasoning.

---

### ⏱️ Temporal Consistency

* <a href="https://dl.acm.org/doi/abs/10.1145/3386569.3392457" target="_blank"><strong>tOF</strong></a>
  <br> Measures how consistent optical flow is across frames.
  <br>📌 Lower tOF = smoother motion continuity.

## Star History

[![Star History Chart](https://api.star-history.com/chart?repos=CMLab-Korea/Awesome-3D-Low-Level-Vision&type=date&legend=top-left&sealed_token=lWs-tmeug2yZ5D-t3rhl1TLSjZ6EALtvLXx8fnlaynDs5NfGsMkyIB0naJ6XgCbaOaMSu3r_NNOEdyelorgSALIRsJ8u6wJ0BhJ_woMmIqTGgCTRbMpURQ)](https://www.star-history.com/?repos=CMLab-Korea%2FAwesome-3D-Low-Level-Vision&type=date&legend=top-left)
