# VALiDATe: the labels of the VALiDATe29 squirrel monkey atlas

The labels of the VALiDATe29 atlas (Schilling et al., 2017), on the templates of tpl-VALiDATe29: 80
labels in all. 18 are cortical, nine regions in each hemisphere: prefrontal cortex, premotor cortex,
primary motor cortex, supplementary motor area, cingulate cortex, anterior and posterior parietal
cortex, parietal ventral and secondary somatosensory areas (one region), and primary visual cortex.
57 are white matter: 25 tracts in each hemisphere (among them the limbs of the internal capsule, the
superior longitudinal fasciculi I to III, the cingulum, the uncinate fasciculus, the corona radiata
and the corticospinal tract) and 7 single labels for both hemispheres (body, genu and splenium of
the corpus callosum, fornix, anterior and posterior commissures, and the optic tract with the optic
radiation). The last 5 are the third ventricle, the left and right lateral ventricles and the left
and right claustrum. The paper counts "a total of 81 labels, comprised of 18 gray matter parcels and
57 white matter tracks (6 additional labels are ventricles)".

The atlas does not cover the whole brain: its labels fill 551,675 of the 1,223,334 voxels of the
brain mask (45%), and the other cortical areas, the subcortical gray matter except the claustrum,
and the cerebellar cortex have no label.

## Methods

The cortical and white matter labels come from three brains of the ex vivo templates. After their ex
vivo scans, the brains were cut coronally into 50 μm sections on a freezing microtome; the block
face was photographed before every third section, and every sixth section was stained for Nissl
substance (cresyl violet) and digitized at 20×. An experienced neuroanatomist drew the 18 cortical
regions on the digitized sections, from their cytoarchitecture, in ITK-SNAP 2.4.0. The labels were
carried from the micrographs to the block-face photographs and then to the brain's ex vivo
diffusion-weighted scan with the multi-step registration of Choe et al. (2011), whose errors were
about one MRI voxel (300 μm) in that study. Gao et al. (2014) and Sun et al. (2015) describe the
procedure further. The paper places the 18 regions "in the frontal and parietal lobes", although the
primary visual cortex is one of them.

The white matter labels come from deterministic tractography of the same brains' ex vivo diffusion
scans in DSI Studio (Yeh et al., 2013). Seed regions and the trimming of the tracts followed tracer
studies of the macaque brain (Schmahmann and Pandya, 2006), given the similar structure of the two
brains, and the tracking parameters were tuned by hand for each bundle. Each tract's fiber density
map was thresholded into a binary mask, which a neuroanatomist with expertise in nonhuman primates
checked. Gao et al. (2016) describe the procedure, for an earlier atlas of 49 tracts in three
animals.

In each brain, the cortical and white matter labels were merged into one image and carried into the
space of the templates with the transforms of the brain's ex vivo b = 0 volume. A majority vote then
gave each voxel one label, one that at least two of the three brains gave it. The paper does not say
where the ventricle and claustrum labels come from.

The authors note two limitations: the labels come from only three brains, hence the simple majority
vote, and thin structures are not resolved completely, so that where the external capsule, claustrum
and extreme capsule meet, narrowing "to a width of a few hundred microns", these tracts are
discontinuous. Some labels are tiny: the right claustrum has 3 voxels, the right extreme capsule 53,
the posterior commissure 61. No source reports an evaluation of the labels in the space of the
templates; the paper shows them in use, as seeds for tractography in four monkeys not used to make
them.

## Files

- `tpl-VALiDATe29_atlas-VALiDATe_res-1_dseg.nii.gz`: the labels, on the 0.3 mm grid of the
  templates: the voxels of the authors' `VALiDATe3-labels.nii.gz` ("WM and GM label maps"), stored
  as int16 without scaling.
- `tpl-VALiDATe29_atlas-VALiDATe_dseg.tsv`: one row per line of the authors' list,
  `VALiDATe-labels.txt`, 87 rows, in BIDS columns since TemplateFlow 2.0: `index`, `name`,
  `abbreviation`, `tissue` (GM, WM or Other, the section of the authors' list) and `comment` (the
  authors' note on the label). `tpl-VALiDATe29_atlas-VALiDATe_dseg.json` describes the last two.

The table keeps the seven rows that label no voxel, as the authors' list has them: 22, 29, 42 and 95
are not used (29 and 42 for when "future versions will seperate l/r F" and "will separate l/r OT",
the fornix and the optic tract, now single labels), 65 and 66 are the arcuate fasciculus ("not
currently used, AF presence in NHPs is debated") and 92 the fourth ventricle ("does not currently
exist").

`scripts/convert_labels.py` writes the table from the authors' list, in the columns of TemplateFlow
1.x; the version of December 2021 could not run. In December 2026, TemplateFlow made it run, with
two corrections: label 54, the right twin of label 53 with the abbreviation of branch I (ILFI), is
now `r_inferior_longitudinal_fasciculus_branch_I`, where the list names it branch II, which has
labels 75 and 76; labels 96 and 97 (claustrum), without abbreviation in the list, had "(extend)" as
abbreviation and now have n/a, "extend" remaining their comment. The rest is as the authors give it,
including "Cing" for both the cingulate cortex (9, 10) and the cingulum (37, 38).

The authors distribute the labels with the templates in their NITRC project
https://www.nitrc.org/projects/validate29/.

## License

CC BY 4.0 (Creative Commons Attribution 4.0 International), as the download agreement of the
authors' NITRC release 1.2 states.

## References

- Choe AS, Gao Y, Li X, Compton KB, Stepniewska I, Anderson AW (2011). Accuracy of image
  registration between MRI and light microscopy in the ex vivo brain. Magn Reson Imaging
  29(5):683-692. https://doi.org/10.1016/j.mri.2011.02.022
- Gao Y, Khare SP, Panda S, Choe AS, Stepniewska I, Li X, Ding Z, Anderson A, Landman BA (2014). A
  brain MRI atlas of the common squirrel monkey, Saimiri sciureus. Proc SPIE 9038:90380C.
  https://doi.org/10.1117/12.2043589
- Gao Y, Parvathaneni P, Schilling KG, Wang F, Stepniewska I, Xu Z, Choe AS, Ding Z, Gore JC, Chen
  LM, Landman BA, Anderson AW (2016). A 3D high resolution ex vivo white matter atlas of the common
  squirrel monkey (Saimiri sciureus) based on diffusion tensor imaging. Proc SPIE 9784:97843K.
  https://doi.org/10.1117/12.2217325
- Schilling KG, Gao Y, Stepniewska I, Wu TL, Wang F, Landman BA, Gore JC, Chen LM, Anderson AW
  (2017). The VALiDATe29 MRI Based Multi-Channel Atlas of the Squirrel Monkey Brain.
  Neuroinformatics 15(4):321-331. https://doi.org/10.1007/s12021-017-9334-0
- Schmahmann JD, Pandya DN (2006). Fiber Pathways of the Brain. Oxford University Press, New York.
  https://doi.org/10.1093/acprof:oso/9780195104233.001.0001
- Sun P, Parvathaneni P, Schilling KG, Gao Y, Janve V, Anderson A, Landman BA (2015). Integrating
  histology and MRI in the first digital brain of common squirrel monkey, Saimiri sciureus. Proc
  SPIE 9417:94171T. https://doi.org/10.1117/12.2081443
- Yeh FC, Verstynen TD, Wang Y, Fernández-Miranda JC, Tseng WYI (2013). Deterministic diffusion
  fiber tracking improved by quantitative anisotropy. PLoS One 8(11):e80713.
  https://doi.org/10.1371/journal.pone.0080713
