# The VALiDATe29 MRI Based Multi-Channel Atlas of the Squirrel Monkey Brain

VALiDATe29 ("VAnderbiLt Digital ATlas of the squirrel monkey brain") is a set of co-registered MRI
templates of the squirrel monkey brain, from 29 animals of two species, with a brain mask and an
atlas of cortical and white matter labels. Schilling et al. (2017) built it at the Vanderbilt
University Institute of Imaging Science and present it as "the first digital atlas of the normal
squirrel monkey brain". Its seven templates are three in vivo structural contrasts (PD-, T1- and
T2*-weighted), two in vivo diffusion maps (fractional anisotropy, FA, and mean diffusivity, MD) and
two ex vivo templates (a structural contrast and FA), each the average of the scans of that
contrast. The authors distribute it in their NITRC project
https://www.nitrc.org/projects/validate29/. TemplateFlow's other nonhuman primate template, NMT31Sym
of the rhesus macaque, is independent of it.

## Participants

29 squirrel monkeys, "young adult to adult-aged": 21 *Saimiri sciureus* and 8 *Saimiri boliviensis*,
pooled because the literature describes no differences between the brains of the two species; 27
males and 2 females, aged 2.6 to 15.6 years (mean 6.0, SD 3.9). They had been scanned for different
projects, so each template averages its own subset of animals (below), all on a Varian 9.4 T system,
in vivo under isoflurane anaesthesia. For the ex vivo scans, six brains were perfusion-fixed,
immersed for three weeks in phosphate-buffered saline with 1 mM Gd-DTPA, and scanned in Fomblin.

| Template | Animals | Acquisition |
|---|---|---|
| PD-weighted, in vivo | 18 | 3D gradient echo, TR 5 ms, TE 2.02 ms, flip angle 15°, 0.5 mm isotropic |
| T1-weighted, in vivo | 12 | Fast inversion recovery gradient echo; final protocol TR 3000 ms, TE 2.8 ms, TI 600 ms, 0.5 × 0.5 × 1 mm, 28 slices |
| T2*-weighted, in vivo | 22 | Multislice gradient echo, TR 500 ms, TE 20 ms, 0.125 × 0.125 × 1 mm, 28 slices |
| FA and MD, in vivo | 7 | Spin-echo EPI; final protocol 0.9 mm isotropic, b = 2500 s/mm², 86 directions |
| Structural, ex vivo | 6 | 3D gradient echo, TR 50 ms, TE 3 ms, flip angle 45°, 0.2 mm isotropic |
| FA, ex vivo | 5 | 3D spin-echo EPI, 0.3 mm isotropic, b = 6000 s/mm², 101 directions (a sixth scan was corrupted) |

The T1-weighted and in vivo diffusion protocols changed over time; earlier scans had other voxel
sizes. The authors call the PD-weighted contrast "proton density/T1-weighted". Ten of the 12
T1-weighted animals are among the 18 PD-weighted ones; the paper does not say which animals had the
other scans, whether the ex vivo brains came from animals scanned in vivo, or the sex and age of
each subset.

## Methods

Every scan was corrected for intensity non-uniformity with N3 (Sled et al., 1998) and
brain-extracted with BET (Smith, 2002), with every mask checked, and corrected by hand where needed,
in ITK-SNAP. The diffusion scans were corrected with FSL's topup (Andersson et al., 2003) and eddy,
and FA and MD computed from fitted tensors.

The templates were built with the iterative registrations of the MNI's nonlinear templates, in the
space of the PD-weighted scans. One animal was the first target; the 17 others were registered to it
with seven parameters, initialized with landmarks placed by hand, and averaged. The average was
realigned so that the midsagittal plane is x = 0 and the posterior commissure (PC) lies directly
behind the anterior commissure (AC), which is the origin, and resampled to 0.3 mm. Linear iterations
with 9 and then 12 parameters followed, then three nonlinear iterations with ANIMAL (Collins et al.,
1995), on deformation grids of 3, 2 and 1 mm, each unbiased by applying the inverse of the average
deformation to the new average: their result is the PD-weighted template.

The other scans were brought into this space: the T1-weighted and T2*-weighted scans by registration
to the same animal's other scans where possible (10 and 13 animals; for the T1-weighted scans, to
the PD-weighted scan), the others with ANIMAL (2 and 9); the diffusion scans, in vivo and ex vivo,
through their b = 0 volumes, registered to the T2*-weighted template; the ex vivo structural scans
the same way. To match the template, the affine registrations enlarged the ex vivo brains by 5.0% to
8.6% along the three axes, which the authors relate to tissue shrinkage. The paper does not say how
the brain mask of the atlas was made.

The images have 212 × 212 × 212 voxels of 0.3 mm, in RAS orientation, with the AC at voxel (105,
105, 105) and the AC-PC line along y: in the authors' words, "similar to the common Talairach space
as well as other common NHP atlases", unlike those of an existing 2D histological atlas, based on
landmarks of the skull.

## Atlases

The atlas `VALiDATe` has 80 labels: 18 cortical labels (nine regions in each hemisphere) drawn on
Nissl-stained sections, 57 white matter labels from diffusion tractography, three ventricles and the
left and right claustrum. The cortical and white matter labels were defined in three ex vivo brains,
carried into the template's space and combined by majority vote. The paper counts 81 labels.
[docs/atlases/VALiDATe.md](docs/atlases/VALiDATe.md) describes how they were made and their table.

## Files

The files come from the authors' `VALiDATe29.zip`. Release 1.0 (February 2017) holds the images and
the label list; releases 1.1 and 1.2 (December 2021) add a license file, as their notes say, and the
images and label list of 1.2 are byte for byte those of 1.0. The authors' templates are float32,
brain-masked, with NaN where they have no data. Oscar Esteban added the template to TemplateFlow in
December 2021 (templateflow/templateflow#112), with the authors' grid and affine, and the brain mask
and labels as uint8 with the authors' voxels.

In December 2026, TemplateFlow wrote the seven templates again from release 1.2 (see `CHANGES`). The
copies of 2021 had been cast to int16 without scaling, so that the three FA and MD templates kept 2
or 3 values; the other four had then been rescaled and wrapped past the int16 limits, keeping 130 to
245 values. The templates now hold the authors' values, NaN set to 0, as int16 with a scaling slope
(`scl_slope` = max(x[x > 0]) / 32767, `scl_inter` 0; `scripts/rescale_images.py`), so they read as
the authors' values within a bound that `CHANGES` gives for each (0.0047 for the T1w, 1.6e-05 for
FA, 2.3e-08 for MD), except where FA and MD are clipped to the range their definitions allow: the
authors' FA templates exceed 1 in 142 voxels (in vivo, up to 1.194) and in 1 voxel (ex vivo, 1.014),
and their MD template is negative in 4 voxels (down to -3.6e-05), nearly all at the edge of the
brain mask. Every image now carries NIfTI sform and qform codes 5 (template) instead of 4 (MNI152)
(`scripts/set_xform_codes.py` for the mask and the labels, which keep their voxels; the labels are
stored as int16 without scaling instead of uint8, `scripts/set_storage.py`).

The T1-weighted template has no data, now 0, in 85,130 voxels of the brain mask (7%): its 19 lowest
slices (z = -18.6 to -13.2 mm) and parts of those up to z = -7.5 mm, which the paper does not
mention. The ex vivo structural template lacks 4,050 voxels scattered over the mask; the other
templates lack fewer than 100.

TemplateFlow 2.0 names the in vivo T2*-weighted template `T2starw` (it was `T2w`). The ex vivo
template keeps the suffix `T1w`, although the authors call it "structural", because of the "very
different relaxation rates ex vivo" of fixed tissue. TemplateFlow 2.0 also corrects "Landmann B.A."
to "Landman BA" among the authors in `template_description.json`.

| Files | Authors' file | Content |
|---|---|---|
| `res-1` `desc-brain_PD` | `VALiDATe18-pd.nii.gz` | PD-weighted template, at 0.3 mm |
| `res-1` `desc-brain_T1w` | `VALiDATe12-t1.nii.gz` | T1-weighted template |
| `res-1` `desc-brain_T2starw` | `VALiDATe22-t2.nii.gz` | T2*-weighted template |
| `res-1` `desc-brain_FA`, `desc-brain_MD` | `VALiDATe7-invivo-fa.nii.gz`, `VALiDATe7-invivo-md.nii.gz` | In vivo FA and MD templates |
| `res-1` `desc-exvivo_T1w` | `VALiDATe6-exvivo-structural.nii.gz` | Ex vivo structural template |
| `res-1` `desc-exvivo_FA` | `VALiDATe5-exvivo-fa.nii.gz` | Ex vivo FA template |
| `res-1` `desc-brain_mask` | `VALiDATe-brainmask.nii.gz` | Brain mask |
| `atlas-VALiDATe` | `VALiDATe3-labels.nii.gz`, `VALiDATe-labels.txt` | The atlas (above) |

## License

The template and its atlas are distributed under CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`), as the
download agreement of the authors' NITRC release 1.2 states ("CC-BY: Attribution 4.0
International"); its `LICENSE.txt` is the text of TemplateFlow's `LICENSE`. Release 1.0 had no
license file. Before TemplateFlow 2.0, TemplateFlow gave the license as "CC-BY", without a version.

## References

- Andersson JLR, Skare S, Ashburner J (2003). How to correct susceptibility distortions in spin-echo
  echo-planar images: application to diffusion tensor imaging. NeuroImage 20(2):870-888.
  https://doi.org/10.1016/S1053-8119(03)00336-7
- Collins DL, Holmes CJ, Peters TM, Evans AC (1995). Automatic 3-D model-based neuroanatomical
  segmentation. Hum Brain Mapp 3(3):190-208. https://doi.org/10.1002/hbm.460030304
- Schilling KG, Gao Y, Stepniewska I, Wu TL, Wang F, Landman BA, Gore JC, Chen LM, Anderson AW
  (2017). The VALiDATe29 MRI Based Multi-Channel Atlas of the Squirrel Monkey Brain.
  Neuroinformatics 15(4):321-331. https://doi.org/10.1007/s12021-017-9334-0
- Sled JG, Zijdenbos AP, Evans AC (1998). A nonparametric method for automatic correction of
  intensity nonuniformity in MRI data. IEEE Trans Med Imaging 17(1):87-97.
  https://doi.org/10.1109/42.668698
- Smith SM (2002). Fast robust automated brain extraction. Hum Brain Mapp 17(3):143-155.
  https://doi.org/10.1002/hbm.10062
