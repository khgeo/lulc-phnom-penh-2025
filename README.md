# Land Use and Land Cover of Phnom Penh, 2025

A 10 m, six-class land use and land cover (LULC) map of Phnom Penh municipality for 2025, built in Google Earth Engine with a hierarchical method: a rule-based water mask, then Random Forest for the other five classes.

**Interactive app:** https://gee-geotech.projects.earthengine.app/view/lulcpp2025

![LULC 2025 Phnom Penh: map and accuracy assessment](images/01_map_accuracy.webp)

## Why this map

Phnom Penh is changing quickly, but the land cover maps available for the city are too coarse, out of date, or trained on global samples that do not represent the local tropical landscape well. This study produces a locally trained map and tests it against the main global products using the same local reference samples.

## Data and method

| Item | Detail |
| --- | --- |
| Period | 1 January to 31 December 2025 (50 Sentinel-2 scenes) |
| Sensors | Sentinel-1 SAR, Sentinel-2 MSI, Landsat 8/9, NASADEM |
| Classes | Water, Trees/Forest, Built-up, Barren, Cropland/Paddy, Grassland |
| Step 1: water | Rule-based mask: MNDWI > -0.1, NDWI > -0.05, AWEI > -0.1, NIR < 0.18 and Sentinel-1 VV < -10 dB, followed by a focal mode filter. The SAR condition stops building shadows from being mapped as water. |
| Step 2: other classes | Random Forest (200 trees, seed 42) on 34 spectral, temporal, SAR and terrain features |
| Samples | 70% training (n = 560), 30% independent hold-out test (n = 227) |
| Cross-validation | 5-fold (seed 99) on the training set |
| Platform | Google Earth Engine |

![Method framework](images/fig1_framework.png)

## Accuracy

| Measure | Value |
| --- | --- |
| Hold-out overall accuracy | 96.48% (95% CI 94.1 to 98.9%) |
| Hold-out kappa | 0.956 |
| 5-fold CV overall accuracy | 93.40% |
| 5-fold CV kappa | 0.917 |
| Macro F1 | 96.35% |
| Water recall | 95.10% |

Per-class accuracy on the hold-out set:

| Class | Producer's accuracy (%) | User's accuracy (%) | F1 (%) | n |
| --- | --- | --- | --- | --- |
| Water (rule-based) | 95.1 | n/a | n/a | 162 |
| Trees/Forest | 98.1 | 98.1 | 98.1 | 53 |
| Built-up | 100.0 | 95.8 | 97.9 | 46 |
| Barren | 90.5 | 97.4 | 93.8 | 42 |
| Cropland/Paddy | 94.9 | 97.4 | 96.1 | 39 |
| Grassland | 97.9 | 93.9 | 95.8 | 47 |

![Per-class accuracy and area by class](images/fig3_classes_area.png)

## Classifier comparison and global products

![Classifier comparison, global product benchmark and sensor ablation](images/fig2_accuracy_results.png)

The same results as shown in the app:

![App panels: classifier comparison, global product benchmark and sensor ablation](images/02_comparison_ablation.webp)

All four classifiers were trained and tested under the same conditions.

| Classifier | Hold-out OA (%) | 5-fold CV OA (%) |
| --- | --- | --- |
| Random Forest (selected) | 96.48 | 93.40 |
| Gradient Boosted Trees | 95.15 | 92.88 |
| CART | 90.31 | 86.91 |
| SVM | 89.87 | 89.12 |

Three global products were remapped to the same six classes and checked against the same local samples (n = 244):

| Product | Overall accuracy (%) | Difference from this study |
| --- | --- | --- |
| This study (Random Forest) | 96.48 | |
| ESA WorldCover 2021 | 77.05 | -19.4 points |
| Dynamic World 2025 | 63.64 | -32.8 points |
| ESRI Land Cover 2025 | 50.62 | -45.9 points |

ESRI Land Cover detected only 5.5% of the tree samples in Phnom Penh.

## What each data source adds

A sensor ablation test added data step by step:

| Input | Hold-out OA (%) |
| --- | --- |
| A: Sentinel-2 optical only | 90.31 |
| B: + temporal composites | 94.71 |
| C: + Sentinel-1 SAR | 96.04 |
| D: full stack (+ Landsat and terrain) | 96.48 |

The full stack is 6.17 points more accurate than optical data alone. Temporal compositing adds the most (4.40 points).

## Area statistics, 2025

See panel (b) of the per-class figure above.

| Class | Area (km²) | Share |
| --- | --- | --- |
| Built-up | 243.24 | 35.1% |
| Grassland | 150.38 | 21.7% |
| Trees/Forest | 84.56 | 12.2% |
| Barren | 82.30 | 11.9% |
| Cropland/Paddy | 78.66 | 11.3% |
| Water | 54.57 | 7.9% |
| **Total** | **693.71** | |

## Known limitation

Narrow streams and canals that are visible in Sentinel-2 true colour images are not always captured by the water rule. MNDWI and AWEI use SWIR bands at 20 m resolution, so channels narrower than about 20 m give mixed pixels. This is why water recall is 95.1% rather than higher.

## App views

The app has single, split and 12-panel views. The 12-panel view compares the four classifiers, the three global products, land surface temperature, true colour, Sentinel-1 VV, MNDWI and NDVI side by side.

![Twelve-panel comparison view](images/03_twelve_view.webp)

## Related tool

The same Earth Engine workflow (composites, indices, sampling, labelling and Random Forest classification) is available as a QGIS plugin: [GEE LULC Toolkit](https://github.com/khgeo/gee-lulc-toolkit).

## Code

The Earth Engine script will be added to this repository.

## Citation

Yam, S. et al. High-resolution six-class land use and land cover map of Phnom Penh 2025 using hierarchical water extraction and Random Forest in Google Earth Engine. Manuscript in preparation.

## Licence

Text, figures and map outputs are licensed under [CC BY 4.0](LICENSE). Basemap imagery in the app screenshots is from Google and remains subject to Google's terms.

The charts in `images/fig*.png` are built from the study's results by `tools/make_figures.py`.

## Author

YAM Sarath, Royal University of Phnom Penh, Cambodia
